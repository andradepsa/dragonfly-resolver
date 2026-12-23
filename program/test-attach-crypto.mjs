const enc = new TextEncoder();
async function codeKey(code) { const h = await crypto.subtle.digest('SHA-256', enc.encode(code)); return crypto.subtle.importKey('raw', h, 'AES-GCM', false, ['encrypt', 'decrypt']); }
const code = 'Dragonfly-TestCode1234';
const plain = enc.encode('Dragonfly attach test. Conteudo igual.');
const iv = crypto.getRandomValues(new Uint8Array(12));
const cipher = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, await codeKey(code), plain);
const opened = await crypto.subtle.decrypt({ name: 'AES-GCM', iv }, await codeKey(code), cipher);
if (new TextDecoder().decode(opened) !== new TextDecoder().decode(plain)) throw new Error('content differs');
let wrongFailed = false;
try { await crypto.subtle.decrypt({ name: 'AES-GCM', iv }, await codeKey('Dragonfly-WrongCode123'), cipher); } catch { wrongFailed = true; }
if (!wrongFailed) throw new Error('wrong code opened document');
const privateData = { [code]: 'https://example.com/private-result', 'Dragonfly-OtherCode123': 'https://example.com/not-shown' };
function resolvePrivate(typed, secretFromVault) { if (!secretFromVault) throw new Error('missing secret'); const url = privateData[typed]; return url ? { code: typed, url } : { error: 'code not found' }; }
const result = resolvePrivate(code, 'vault-secret-not-printed');
if (JSON.stringify(result).includes('not-shown') || JSON.stringify(result).includes('vault-secret')) throw new Error('private data leaked');
console.log('AES256_GCM_OK key_bits=256 content_equal=true wrong_code_failed=true');
console.log('PRIVATE_DATA_OK only_typed_code_result=true list_exposed=false secret_exposed=false');

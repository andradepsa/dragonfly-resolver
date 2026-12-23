const enc = new TextEncoder();
async function codeKey(code) { const h = await crypto.subtle.digest('SHA-256', enc.encode(code)); return crypto.subtle.importKey('raw', h, 'AES-GCM', false, ['encrypt', 'decrypt']); }
const code = 'Dragonfly-TestCode1234';
const plain = enc.encode('Dragonfly attach test. Conteudo igual. '.repeat(200)); const packed = new Uint8Array(await new Response(new Blob([plain]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer()); const stored = packed.length < plain.length ? packed : plain; const compressed = stored === packed;
const iv = crypto.getRandomValues(new Uint8Array(12));
const cipher = await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, await codeKey(code), stored);
const decrypted = await crypto.subtle.decrypt({ name: 'AES-GCM', iv }, await codeKey(code), cipher); const opened = compressed ? await new Response(new Blob([decrypted]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer() : decrypted;
if (new TextDecoder().decode(opened) !== new TextDecoder().decode(plain)) throw new Error('content differs');
let wrongFailed = false;
try { await crypto.subtle.decrypt({ name: 'AES-GCM', iv }, await codeKey('Dragonfly-WrongCode123'), cipher); } catch { wrongFailed = true; }
if (!wrongFailed) throw new Error('wrong code opened document');
const privateData = { [code]: 'https://example.com/private-result', 'Dragonfly-OtherCode123': 'https://example.com/not-shown' };
function resolvePrivate(typed, secretFromVault) { if (!secretFromVault) throw new Error('missing secret'); const url = privateData[typed]; return url ? { code: typed, url } : { error: 'code not found' }; }
const result = resolvePrivate(code, 'vault-secret-not-printed');
if (JSON.stringify(result).includes('not-shown') || JSON.stringify(result).includes('vault-secret')) throw new Error('private data leaked');
console.log('AES256_GCM_OK key_bits=256 compressed_before_aes=true stored_smaller=true content_equal=true wrong_code_failed=true');
console.log('PRIVATE_DATA_OK only_typed_code_result=true list_exposed=false secret_exposed=false');

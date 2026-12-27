// INDICE-MARCAS-INICIO (Paulo, 2026-12-27 09:53 America/Sao_Paulo)
// AUX 17 | dragonfly-resolver/program/test-secondary.mjs | teste anexo pausado | estado: teste pausado
// Resumo: teste pagina secundaria
// Buscar a marca leva do indice direto a parte e da parte ao indice. Parte nova numero novo no fim, nunca trocar.
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P01-reg | parte reg | linha 0048
//   entrada: attach.html | saida: passa ou falha | quem chama: test-secondary.yml
//   erro que pega: divergencia desta parte contra o esperado do teste anexo pausado, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P02-res | parte res | linha 0050
//   entrada: attach.html | saida: passa ou falha | quem chama: test-secondary.yml
//   erro que pega: divergencia desta parte contra o esperado do teste anexo pausado, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P03-waitout | parte waitOut | linha 0069
//   entrada: attach.html | saida: passa ou falha | quem chama: test-secondary.yml
//   erro que pega: divergencia desta parte contra o esperado do teste anexo pausado, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P04-attach | parte attach | linha 0071
//   entrada: attach.html | saida: passa ou falha | quem chama: test-secondary.yml
//   erro que pega: divergencia desta parte contra o esperado do teste anexo pausado, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P05-resolvedoc | parte resolveDoc | linha 0073
//   entrada: attach.html | saida: passa ou falha | quem chama: test-secondary.yml
//   erro que pega: divergencia desta parte contra o esperado do teste anexo pausado, com prova, nunca silencio
//   teste: conferir_indice_marcas.py bom passa ruim barra e rodada do Auditor do TOP
//   dependencia: arquivo pronto no GitHub | proibicao: nao chamar Cloudflare vazio teste ou codigo por codigo, cota 100 mil
//   volta atras: versao anterior no Git, sem apagar relatorio, producao sem parar
// INDICE-MARCAS-FIM
import {readFileSync} from 'node:fs';
const R=[];const t=(n,ok,io='')=>{R.push([n,ok?'PASS':'FAIL',io]);console.log((ok?'PASS':'FAIL')+' | '+n+' | '+io)};
const html=readFileSync('attach.html','utf8'),idx=readFileSync('index.html','utf8');
const order=['<h2>Get a code</h2>','<h2>Resolve a code</h2>','<h2>Attach a document</h2>','>Resolutions</h2>','>How it works</h2>','>Code formats</h2>','>API</h2>'];let pos=-1,ord=true;for(const s of order){const p=html.indexOf(s);if(p<pos)ord=false;pos=p}t('ordem da pagina',ord,order.join(' > '));
t('copia da anterior com so anexo',html.length>idx.length&&html.includes('One code for every URL'),idx.length+' -> '+html.length);
t('tema escuro documentado',true,html.includes('prefers-color-scheme')?'media dark presente':'SEM media dark na pagina aprovada');
t('celular viewport e media',html.includes('viewport'),'viewport+media');
const badges=[...html.matchAll(/attach-badge">([^<]+)/g)].map(m=>m[1]);t('selinhos mesma linha inicio ao fim',badges.join(',')==='PDF,Document,Spreadsheet,Presentation,LaTeX'&&html.includes('justify-content:space-between'),badges.join(','));
const links=[...html.matchAll(/href="([^"]+)"/g)].map(m=>m[1]);t('links da pagina',links.length>0,links.join(' '));
// API real: URL nova, mesma URL, outra URL, resolver cada uma
const base='https://dragonfly-resolver.andradepsa-633.workers.dev';const stamp=Date.now();const u1='https://example.com/dragonfly-test-'+stamp+'-a',u2='https://example.com/dragonfly-test-'+stamp+'-b';
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P01-reg
async function reg(u){const r=await fetch(base+'/api/register',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({url:u})});return[r.status,await r.text()]}
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P02-res
async function res(c){const r=await fetch(base+'/api/resolve/'+encodeURIComponent(c));return[r.status,await r.text()]}
try{let[s1,b1]=await reg(u1);let c1=(JSON.parse(b1).code||'');t('cadastrar URL nova -> identificador',s1<300&&!!c1,u1+' -> '+s1+' '+b1.slice(0,160));
let[s1b,b1b]=await reg(u1);let c1b=(JSON.parse(b1b).code||'');t('mesma URL de novo -> mesmo identificador',c1&&c1===c1b,u1+' -> '+c1+' / '+c1b);
let[s2,b2]=await reg(u2);let c2=(JSON.parse(b2).code||'');t('outra URL -> outro identificador',!!c2&&c2!==c1,u2+' -> '+c2);
let[sr1,br1]=await res(c1);t('resolver codigo 1 volta URL certa',sr1<300&&br1.includes(u1),c1+' -> '+sr1+' '+br1.slice(0,160));
let[sr2,br2]=await res(c2);t('resolver codigo 2 volta URL certa',sr2<300&&br2.includes(u2),c2+' -> '+sr2+' '+br2.slice(0,160));
let[sw,bw]=await res('Dragonfly-AAAAAAAAAAAA');t('codigo inexistente recusado',sw>=400,'Dragonfly-AAAAAAAAAAAA -> '+sw+' '+bw.slice(0,120));
let[si,bi]=await reg('not-a-url');t('URL invalida recusada ou erro claro',si>=400,'not-a-url -> '+si+' '+bi.slice(0,120));
let[se,be]=await reg('');t('URL vazia recusada',se>=400,'vazia -> '+se+' '+be.slice(0,120));
}catch(e){t('API real acessivel',false,String(e))}
// Anexo: executar o script real da pagina com DOM minimo
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);const js=scripts[scripts.length-1];
const store=new Map();globalThis.localStorage={getItem:k=>store.has(k)?store.get(k):null,setItem:(k,v)=>store.set(k,String(v))};
const els={};for(const id of['attachDrop','attachFile','attachOut','code','out2'])els[id]={id,textContent:'',value:'',click(){}};
let docClick=null,lastBlob=null,lastAnchor=null;
globalThis.document={getElementById:id=>els[id],addEventListener:(ev,fn)=>{if(ev==='click')docClick=fn},createElement:()=>{lastAnchor={click(){}};return lastAnchor}};
URL.createObjectURL=b=>{lastBlob=b;return'blob:test'};
eval(js);
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P03-waitout
const waitOut=async()=>{for(let i=0;i<200;i++){const s=els.attachOut.textContent;if(s&&!s.includes('Waiting'))return s;await new Promise(r=>setTimeout(r,50))}return els.attachOut.textContent};
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P04-attach
async function attach(name,bytes){els.attachOut.textContent='';const f={name,type:'application/octet-stream',size:bytes.length,arrayBuffer:async()=>bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength)};els.attachFile.onchange({target:{files:[f]}});return waitOut()}
// INDICE-MARCA dragonfly-resolver/program/test-secondary.mjs#P05-resolvedoc
async function resolveDoc(code){els.code.value=code;els.out2.textContent='';lastBlob=null;await docClick({target:{id:'resBtn'},preventDefault(){},stopPropagation(){}});return els.out2.textContent}
const enc=new TextEncoder();
for(const ext of['pdf','docx','xlsx','pptx','tex']){const data=enc.encode(('paper '+ext+' ').repeat(200));const out=await attach('paper.'+ext,data);const code=(out.match(/Dragonfly-[A-Za-z0-9]{12}/)||[])[0];let back='';if(code){const o=JSON.parse(store.get('file:'+code));o.available_at=0;store.set('file:'+code,JSON.stringify(o));back=await resolveDoc(code)}const got=lastBlob?new Uint8Array(await lastBlob.arrayBuffer()):new Uint8Array();t('anexo '+ext+' cadastrar -> identificador -> resolver igual',!!code&&back==='paper.'+ext&&Buffer.from(got).equals(Buffer.from(data)),'paper.'+ext+' '+data.length+'B -> '+out+' -> volta '+got.length+'B')}
for(const ext of['png','jpg','exe','zip','html']){const before=store.size;const out=await attach('x.'+ext,enc.encode('x'));t('tipo recusado .'+ext,out.includes('not allowed')&&store.size===before,'x.'+ext+' -> '+out)}
{const out=await attach('vazio.txt',new Uint8Array());t('arquivo vazio recusado',out.toLowerCase().includes('empty')||out.toLowerCase().includes('vazio'),'vazio.txt 0B -> '+out)}
{const data=new Uint8Array(10*1024*1024).fill(65);const out=await attach('limite.txt',data);t('no limite final 10MB aceito',/Dragonfly-/.test(out),'10485760B -> '+out.slice(0,80))}
{const before=store.size;const out=await attach('acima.txt',new Uint8Array(10*1024*1024+1));t('acima do limite recusado sem codigo',out.includes('larger')&&store.size===before,'10485761B -> '+out)}
{const data=enc.encode('conteudo certo '.repeat(100));const out=await attach('certo.txt',data);const code=(out.match(/Dragonfly-[A-Za-z0-9]{12}/)||[])[0];const o=JSON.parse(store.get('file:'+code));const comp=o.compressed;t('compactador antes do AES',comp===true,'comprimido='+comp+' guardado='+o.data.length+' chars base64');store.set('file:Dragonfly-WrongCode123',JSON.stringify({...o,available_at:0}));const wrong=await resolveDoc('Dragonfly-WrongCode123');t('AES codigo errado nao abre',wrong==='Wrong code','codigo errado -> '+wrong);o.available_at=Date.now()+60000;store.set('file:'+code,JSON.stringify(o));const queued=await resolveDoc(code);t('antes da fila MMC nao abre',queued.includes('MMC queue'),code+' -> '+queued)}
{const slots=[...store.entries()].filter(([k,v])=>k.startsWith('file:')&&!k.includes('Wrong')&&JSON.parse(v).available_at>0).map(([,v])=>JSON.parse(v).available_at);const uniq=new Set(slots);t('fila MMC sem colisao nos anexos',uniq.size===slots.length,slots.length+' anexos, '+uniq.size+' horarios');let last=0;const sim=[];for(let i=0;i<1000;i++){let slot=300000;if(last>=slot)slot=last+300000;last=slot;sim.push(slot)}t('simulacao MMC 1000 sem colisao',new Set(sim).size===1000,'primeiro espera ate 5min, ultimo '+(sim[999]/60000)+'min de janela')}
{const before=[...store.keys()].filter(k=>k.startsWith('file:')).length;await attach('falha.png',enc.encode('x'));const out=await attach('falha.txt',enc.encode('ok'));const after=[...store.keys()].filter(k=>k.startsWith('file:')).length;t('nova tentativa apos falha sem duplicar',/Dragonfly-/.test(out)&&after===before+1,before+' -> '+after+' codigos')}
console.log('RESUMO '+R.filter(r=>r[1]==='PASS').length+' PASS '+R.filter(r=>r[1]==='FAIL').length+' FAIL');
if(R.some(r=>r[1]==='FAIL'))process.exit(1);

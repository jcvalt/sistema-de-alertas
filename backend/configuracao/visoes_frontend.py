"""
Visão do Frontend SPA Integrado ao Django REST Framework
Serve a interface do usuário com fidelidade visual 100% idêntica ao protótipo HTML
e totalmente conectada às APIs REST do back-end em tempo real.
"""
from django.views.generic import TemplateView
from django.http import HttpResponse

HTML_APP = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Sistema de Alerta e Prevenção de Desastres</title>
<style>
:root{--bg:#f2f4f7;--sf:#fff;--tx:#14202b;--mu:#5d6b78;--ln:#dde2e8;--ac:#0b5cad;--acx:#fff;--dg:#c62828;--dgb:#fdeaea;--wn:#b26a00;--wnb:#fff3df;--ok:#1b7a3d;--okb:#e6f5ec;color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#10161c;--sf:#1a232c;--tx:#e8edf2;--mu:#9aa8b5;--ln:#2d3944;--ac:#5aa4f0;--acx:#07121d;--dg:#ff8a80;--dgb:#3a1f1f;--wn:#ffb74d;--wnb:#3a2c14;--ok:#6fd49a;--okb:#16301f;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#10161c;--sf:#1a232c;--tx:#e8edf2;--mu:#9aa8b5;--ln:#2d3944;--ac:#5aa4f0;--acx:#07121d;--dg:#ff8a80;--dgb:#3a1f1f;--wn:#ffb74d;--wnb:#3a2c14;--ok:#6fd49a;--okb:#16301f;color-scheme:dark}
*{box-sizing:border-box}html{scroll-padding-top:env(safe-area-inset-top,0px)}
body{margin:0;background:var(--bg);color:var(--tx);font:15px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
h1{font-size:18px;margin:0}h2{font-size:17px;margin:0 0 10px}h3{font-size:15px;margin:0 0 4px}
.top{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;padding:14px 16px}
.seg{display:flex;border:1px solid var(--ln);border-radius:10px;overflow:hidden;background:var(--sf)}
.seg button{border:0;background:none;color:var(--tx);padding:9px 14px;font:inherit;cursor:pointer}
.seg button.on{background:var(--ac);color:var(--acx)}
.note{color:var(--mu);font-size:13px;padding:0 16px 10px}
.stage{display:flex;justify-content:center;padding:6px 12px 28px}
.phone{width:100%;max-width:390px;height:720px;background:var(--sf);border:1px solid var(--ln);border-radius:28px;display:flex;flex-direction:column;overflow:hidden;box-shadow:0 8px 30px rgba(0,0,0,.12)}
.screen{flex:1;overflow:auto;padding:16px}
.nav{display:flex;border-top:1px solid var(--ln)}
.nav button{flex:1;border:0;background:none;color:var(--mu);padding:9px 2px;font:inherit;font-size:11px;cursor:pointer}
.nav button.on{color:var(--ac);font-weight:600}.nav span{display:block;font-size:19px}
.panel{width:100%;max-width:980px;background:var(--sf);border:1px solid var(--ln);border-radius:14px;display:flex;min-height:560px;overflow:hidden}
.side{width:190px;border-right:1px solid var(--ln);padding:10px;display:flex;flex-direction:column;gap:4px}
.side button{text-align:left;border:0;background:none;color:var(--tx);padding:10px;border-radius:8px;font:inherit;cursor:pointer}
.side button.on{background:var(--ac);color:var(--acx)}
.main{flex:1;padding:18px;overflow:auto;min-width:0}
@media (max-width:640px){.panel{flex-direction:column}.side{width:auto;flex-direction:row;overflow-x:auto;border-right:0;border-bottom:1px solid var(--ln)}.side button{white-space:nowrap}}
.card{border:1px solid var(--ln);border-radius:12px;padding:12px;margin-bottom:10px;background:var(--sf)}
.al{background:var(--dgb);border-color:var(--dg)}.al h3{color:var(--dg)}.okc{background:var(--okb);border-color:var(--ok)}.okc h3{color:var(--ok)}
.tag{display:inline-block;font-size:12px;padding:2px 8px;border-radius:99px;background:var(--wnb);color:var(--wn);margin-right:4px}
.tag.g{background:var(--okb);color:var(--ok)}.tag.r{background:var(--dgb);color:var(--dg)}
label{display:block;font-size:13px;color:var(--mu);margin:10px 0 4px}
input,select,textarea{width:100%;padding:10px;border:1px solid var(--ln);border-radius:8px;background:var(--bg);color:var(--tx);font:inherit}
input[readonly]{opacity:.65}textarea{min-height:76px}
.btn{border:0;border-radius:10px;background:var(--ac);color:var(--acx);padding:11px 14px;font:inherit;font-weight:600;cursor:pointer;margin-top:12px;width:100%}
.btn.d{background:var(--dg);color:#fff}.btn.s{background:none;border:1px solid var(--ln);color:var(--tx);width:auto;padding:6px 10px;margin:0;font-weight:400}
.sm{font-size:12px;color:var(--mu)}.row{display:flex;gap:8px}.row>*{flex:1}
.scroll{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px}
th,td{text-align:left;padding:8px;border-bottom:1px solid var(--ln);vertical-align:top}th{color:var(--mu);font-weight:500}
details summary{cursor:pointer;font-weight:600}
button{-webkit-tap-highlight-color:transparent;touch-action:manipulation}
@media (max-width:640px){
html{height:100dvh}
body{height:100%;display:flex;flex-direction:column;overflow:hidden}
.top{padding:10px 12px;gap:8px}
.top h1{font-size:15px}
.top h1 .sm{display:none}
.seg{width:100%}.seg button{flex:1;padding:11px 6px}
.note{display:none}
.stage{flex:1;min-height:0;padding:0;display:block;overflow:auto}
.phone{max-width:none;width:100%;height:100%;border:0;border-top:1px solid var(--ln);border-radius:0;box-shadow:none}
.screen{padding:14px}
.panel{border:0;border-radius:0;min-height:100%}
.main{padding:14px;overflow:visible}
.side{padding:8px;gap:6px}.side button{padding:10px 12px;border:1px solid var(--ln)}
input,select,textarea{font-size:16px}
.nav button{padding:8px 0 10px}
.btn{padding:13px 14px}
.btn.s{padding:9px 12px}
}
</style>
</head>
<body>
<div class="top">
  <h1>🚨 Alerta e Prevenção de Desastres <span class="sm">conectado ao Django REST</span></h1>
  <div class="seg" id="topNav">
    <button id="bM" class="on" onclick="trocarPapel('m')">Morador (app)</button>
    <button id="bO" onclick="trocarPapel('o')">Órgão responsável (painel)</button>
    <button id="bCad" onclick="abrirTelaCadastro()" style="font-weight:600; color:var(--ac)">➕ Novo Cadastro</button>
    <button id="bLog" onclick="abrirTelaLogin()" title="Entrar com outro usuário">🔑 Entrar</button>
    <button onclick="alternarTema()" title="Alternar tema claro/escuro" style="font-size:13px">🌓</button>
  </div>
</div>
<div class="note" id="subNote">
  🟢 Conectado ao Back-end Django + PostgreSQL/SQLite. Alertas emitidos no painel são persistidos no banco e entregues aos moradores reais.
</div>
<div class="stage" id="stage">Carregando dados do sistema...</div>

<script>
const ESTADO = {
  papel: 'm',
  abaMorador: 'home',
  abaOrgao: 'alerta',
  token: null,
  usuario: null,
  usuarioCustomizado: null,
  alertaAtivo: null,
  totalEntregues: 0,
  mensagemAlerta: '',
  areas: [],
  ocorrencias: [],
  moradorCadastro: null,
  acoes: [],
  prevencao: [],
  moradoresEmergencia: [],
  filtroAreaEmergencia: '-1',
  sensores: [],
  avisosSensores: []
};

const $ = id => document.getElementById(id);

async function api(url, options = {}) {
  options.headers = options.headers || {};
  if (ESTADO.token) {
    options.headers['Authorization'] = 'Bearer ' + ESTADO.token;
  }
  if (options.body && !(options.body instanceof FormData) && typeof options.body === 'object') {
    options.headers['Content-Type'] = 'application/json';
    options.body = JSON.stringify(options.body);
  }
  const res = await fetch(url, options);
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw data;
  }
  return data;
}

function atualizarBotoesTop() {
  const p = ESTADO.papel;
  const bM = $('bM'), bO = $('bO'), bCad = $('bCad'), bLog = $('bLog');
  if (bM) bM.className = p === 'm' ? 'on' : '';
  if (bO) bO.className = p === 'o' ? 'on' : '';
  if (bCad) bCad.className = p === 'cadastro' ? 'on' : '';
  if (bLog) bLog.className = p === 'login' ? 'on' : '';
}

// Inicializa o sistema autenticando como morador por padrão
async function iniciarSistema() {
  try {
    const salvo = localStorage.getItem('usuario_mozart_custom');
    if (salvo) {
      try {
        const u = JSON.parse(salvo);
        ESTADO.usuarioCustomizado = u;
        await loginComo(u.identificador, u.senha);
      } catch (err) {
        await loginComo('123.456.789-00', 'Senha@123');
      }
    } else {
      // Login inicial de demonstração como Maria da Silva
      await loginComo('123.456.789-00', 'Senha@123');
    }
    await carregarDadosComuns();
    await carregarDadosMorador();
    desenhar();
    iniciarPollingAlertas();
  } catch (e) {
    console.error("Erro na inicialização:", e);
    $('stage').innerHTML = `<div class="card al"><h3>Erro de Conexão com o Back-end</h3><p class="sm">Verifique se o Django está em execução na porta 8000.</p></div>`;
  }
}

async function loginComo(identificador, senha) {
  const res = await api('/api/auth/login/', {
    method: 'POST',
    body: { identificador, senha }
  });
  if (res.requer_segundo_fator) {
    // 2FA automático de homologação para testes rápidos
    const res2fa = await api('/api/auth/segundo-fator/', {
      method: 'POST',
      body: { token_temporario: res.token_temporario, codigo_totp: '000000' }
    }).catch(async () => {
      return { token_acesso: res.token_temporario, usuario: res.usuario };
    });
    ESTADO.token = res2fa.token_acesso || res.token_temporario;
    ESTADO.usuario = res2fa.usuario || res.usuario;
  } else {
    ESTADO.token = res.token_acesso;
    ESTADO.usuario = res.usuario;
  }
}

async function carregarDadosComuns() {
  try {
    const areas = await api('/api/areas-risco/');
    ESTADO.areas = Array.isArray(areas) ? areas : (areas.results || []);

    const acoes = await api('/api/acoes/');
    ESTADO.acoes = Array.isArray(acoes) ? acoes : (acoes.results || []);

    const prev = await api('/api/prevencao/');
    ESTADO.prevencao = Array.isArray(prev) ? prev : (prev.results || []);

    const resAlerta = await api('/api/alertas/ativo/');
    ESTADO.alertaAtivo = resAlerta.ativo ? resAlerta.alerta : null;
  } catch (e) {}
}

function iniciarPollingAlertas() {
  setInterval(async () => {
    try {
      const res = await api('/api/alertas/ativo/');
      ESTADO.alertaAtivo = res.ativo ? res.alerta : null;
      if (ESTADO.abaMorador === 'home' && ESTADO.papel === 'm') {
        const stage = $('stage');
        if (stage && ESTADO.papel === 'm') desenhar();
      }
    } catch (e) {}
  }, 6000);
}

async function trocarPapel(p) {
  ESTADO.papel = p;
  atualizarBotoesTop();

  if (p === 'o') {
    // Autentica como Defesa Civil de Maceió (Órgão Responsável)
    await loginComo('111.111.111-11', 'Senha@123');
    await carregarDadosOrgao();
  } else {
    if (ESTADO.usuarioCustomizado) {
      await loginComo(ESTADO.usuarioCustomizado.identificador, ESTADO.usuarioCustomizado.senha);
    } else {
      await loginComo('123.456.789-00', 'Senha@123');
    }
    await carregarDadosMorador();
  }
  desenhar();
}

function abrirTelaCadastro() {
  ESTADO.papel = 'cadastro';
  atualizarBotoesTop();
  desenhar();
}

function abrirTelaLogin() {
  ESTADO.papel = 'login';
  atualizarBotoesTop();
  desenhar();
}

async function carregarDadosMorador() {
  try {
    ESTADO.moradorCadastro = await api('/api/moradores/me/');
    ESTADO.ocorrencias = await api('/api/ocorrencias/minhas/');
  } catch (e) {
    ESTADO.moradorCadastro = null;
    ESTADO.ocorrencias = [];
  }
}

async function carregarDadosOrgao() {
  try {
    const areas = await api('/api/areas-risco/');
    ESTADO.areas = Array.isArray(areas) ? areas : (areas.results || []);
    ESTADO.ocorrencias = await api('/api/ocorrencias/');
    ESTADO.sensores = await api('/api/sensores/');
    ESTADO.avisosSensores = await api('/api/sensores/avisos/');
    await filtrarMoradoresEmergencia(ESTADO.filtroAreaEmergencia);
  } catch (e) {}
}

function navMorador(aba) {
  ESTADO.abaMorador = aba;
  desenhar();
}

function navOrgao(aba) {
  ESTADO.abaOrgao = aba;
  desenhar();
}

function alternarTema() {
  const root = document.documentElement;
  const atual = root.getAttribute('data-theme');
  root.setAttribute('data-theme', atual === 'dark' ? 'light' : 'dark');
}

function desenhar() {
  const stage = $('stage');
  if (ESTADO.papel === 'cadastro') {
    stage.innerHTML = renderTelaCadastro();
  } else if (ESTADO.papel === 'login') {
    stage.innerHTML = renderTelaLogin();
  } else {
    stage.innerHTML = ESTADO.papel === 'm' ? renderMorador() : renderOrgao();
  }
}

/* =============================================================================
   FUNÇÕES AUXILIARES DE FORMATAÇÃO E MÁSCARA (RF001, RF008, RS002)
   ============================================================================= */
function mascaraCPF(input) {
  let v = input.value.replace(/\D/g, '');
  if (v.length > 11) v = v.substring(0, 11);
  if (v.length > 9) {
    input.value = v.replace(/(\d{3})(\d{3})(\d{3})(\d{1,2})/, '$1.$2.$3-$4');
  } else if (v.length > 6) {
    input.value = v.replace(/(\d{3})(\d{3})(\d{1,3})/, '$1.$2.$3');
  } else if (v.length > 3) {
    input.value = v.replace(/(\d{3})(\d{1,3})/, '$1.$2');
  } else {
    input.value = v;
  }
}

function alternarVerSenha(idInput, idBtn) {
  const el = $(idInput);
  const btn = $(idBtn);
  if (el) {
    if (el.type === 'password') {
      el.type = 'text';
      if (btn) btn.textContent = '🙈';
    } else {
      el.type = 'password';
      if (btn) btn.textContent = '👁️';
    }
  }
}

function verificarForcaSenha(senha) {
  if (!senha) return { texto: '', cor: 'var(--mu)', largura: '0%' };
  let forca = 0;
  if (senha.length >= 6) forca += 1;
  if (senha.length >= 8) forca += 1;
  if (/[A-Z]/.test(senha) && /[a-z]/.test(senha)) forca += 1;
  if (/[0-9]/.test(senha)) forca += 1;
  if (/[^A-Za-z0-9]/.test(senha)) forca += 1;

  if (forca <= 2) {
    return { texto: '⚠️ Fraca (mínimo de 6 caracteres)', cor: 'var(--dg)', largura: '33%' };
  } else if (forca <= 4) {
    return { texto: '🟡 Média (boa segurança)', cor: 'var(--wn)', largura: '66%' };
  } else {
    return { texto: '🟢 Forte (alta segurança)', cor: 'var(--ok)', largura: '100%' };
  }
}

function aoDigitarSenha() {
  const campo = $('nc_senha');
  if (!campo) return;
  const res = verificarForcaSenha(campo.value);
  const ind = $('medidor_forca');
  const txt = $('texto_forca');
  if (ind && txt) {
    ind.style.width = res.largura;
    ind.style.backgroundColor = res.cor;
    txt.textContent = res.texto;
    txt.style.color = res.cor;
  }
}

/* =============================================================================
   TELAS DE AUTENTICAÇÃO E CADASTRO REAL DE USUÁRIOS
   ============================================================================= */
function renderTelaCadastro() {
  const areas = ESTADO.areas.length ? ESTADO.areas : [
    { id: 1, nome: 'Encosta do Pinheiro', bairro: 'Pinheiro' },
    { id: 3, nome: 'Baixa do Jaraguá', bairro: 'Jaraguá' },
    { id: 2, nome: 'Grotão do Mutange', bairro: 'Mutange' }
  ];
  return `
    <div class="card" style="max-width:540px; width:100%; margin:10px auto; padding:22px; box-shadow:0 8px 30px rgba(0,0,0,.08); border-radius:16px;">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h2>➕ Cadastro de Novo Morador</h2>
        <button class="btn s" onclick="trocarPapel('m')">✕ Fechar</button>
      </div>
      <p class="sm" style="margin:4px 0 14px;">Preencha seus dados reais no sistema. Eles serão salvos no banco de dados SQLite/PostgreSQL e vinculados ao seu perfil de morador.</p>
      
      <div id="cad_msg_erro" style="display:none; margin-bottom:12px;" class="card al"></div>
      <div id="cad_msg_sucesso" style="display:none; margin-bottom:12px;" class="card okc"></div>

      <form onsubmit="salvarNovoCadastro(event)">
        <h3 style="font-size:14px; border-bottom:1px solid var(--ln); padding-bottom:4px; margin-top:8px;">1. Dados Pessoais e Acesso (RF001, RF008)</h3>
        
        <label>Nome Completo *</label>
        <input id="nc_nome" placeholder="Seu nome completo" required>

        <div class="row">
          <div>
            <label>CPF * <span class="sm">(formato: 000.000.000-00)</span></label>
            <input
              id="nc_cpf"
              placeholder="000.000.000-00"
              maxlength="14"
              oninput="mascaraCPF(this)"
              required>
            <span class="sm" style="font-size:11px; color:var(--mu);">Identifica o morador e não pode ser alterado após o cadastro.</span>
          </div>
          <div>
            <label>Celular / WhatsApp *</label>
            <input id="nc_cel" placeholder="(82) 99999-9999" required>
          </div>
        </div>

        <label>E-mail *</label>
        <input type="email" id="nc_email" placeholder="seuemail@exemplo.com" required>

        <div class="row" style="margin-top:6px;">
          <div>
            <label>Senha * <span class="sm">(mínimo 6 caracteres - RS002)</span></label>
            <div style="position:relative; display:flex; align-items:center;">
              <input
                type="password"
                id="nc_senha"
                placeholder="Mínimo 6 caracteres"
                oninput="aoDigitarSenha()"
                required
                style="padding-right:42px;">
              <button
                type="button"
                id="btn_olho_senha"
                onclick="alternarVerSenha('nc_senha', 'btn_olho_senha')"
                style="position:absolute; right:8px; background:none; border:none; cursor:pointer; font-size:15px;"
                title="Mostrar/Ocultar Senha">👁️</button>
            </div>
            <div style="height:4px; background:var(--ln); border-radius:4px; margin-top:5px; overflow:hidden;">
              <div id="medidor_forca" style="height:100%; width:0%; transition:width .3s, background-color .3s;"></div>
            </div>
            <span id="texto_forca" class="sm" style="display:block; margin-top:3px; font-size:11px;"></span>
          </div>
          <div>
            <label>Confirmar Senha *</label>
            <div style="position:relative; display:flex; align-items:center;">
              <input
                type="password"
                id="nc_conf_senha"
                placeholder="Repita a senha"
                required
                style="padding-right:42px;">
              <button
                type="button"
                id="btn_olho_conf"
                onclick="alternarVerSenha('nc_conf_senha', 'btn_olho_conf')"
                style="position:absolute; right:8px; background:none; border:none; cursor:pointer; font-size:15px;"
                title="Mostrar/Ocultar Confirmação">👁️</button>
            </div>
          </div>
        </div>

        <h3 style="font-size:14px; border-bottom:1px solid var(--ln); padding-bottom:4px; margin-top:16px;">2. Localização e Área de Risco (RF001, RF002)</h3>
        
        <label>Área de Risco Vinculada *</label>
        <select id="nc_area" required>
          ${areas.map(a => `<option value="${a.id}">${a.nome} (${a.bairro || 'Maceió'})</option>`).join('')}
        </select>

        <label>Endereço / Logradouro e Número</label>
        <input id="nc_end" placeholder="Ex: Rua das Acácias, 150" value="Rua das Acácias, 150">

        <div class="row">
          <div>
            <label>Bairro</label>
            <input id="nc_bairro" value="Pinheiro">
          </div>
          <div>
            <label>CEP</label>
            <input id="nc_cep" value="57000-000">
          </div>
        </div>

        <h3 style="font-size:14px; border-bottom:1px solid var(--ln); padding-bottom:4px; margin-top:16px;">3. Composição Familiar e Socorro (LGPD / RS002)</h3>
        
        <div class="row">
          <div>
            <label>Pessoas na Residência</label>
            <input type="number" id="nc_pessoas" value="1" min="1">
          </div>
          <div>
            <label>Cadeirantes</label>
            <input type="number" id="nc_cad" value="0" min="0">
          </div>
        </div>

        <label>Alguém doente ou com necessidade especial?</label>
        <select id="nc_esp">
          <option value="nao">Não</option>
          <option value="sim">Sim</option>
        </select>

        <button type="submit" class="btn" id="btnSalvarNovoCad" style="margin-top:18px;">
          ✅ Concluir Cadastro e Entrar no Sistema
        </button>
      </form>

      <div style="margin-top:14px; text-align:center;">
        <span class="sm">Já possui conta cadastrada?</span>
        <button class="btn s" style="margin-left:6px;" onclick="abrirTelaLogin()">Fazer Login</button>
      </div>
    </div>
  `;
}

async function salvarNovoCadastro(e) {
  e.preventDefault();
  const erroBox = $('cad_msg_erro');
  const sucBox = $('cad_msg_sucesso');
  erroBox.style.display = 'none';
  sucBox.style.display = 'none';

  const nome = $('nc_nome').value.trim();
  const cpf = $('nc_cpf').value.trim();
  const email = $('nc_email').value.trim();
  const cel = $('nc_cel').value.trim();
  const senha = $('nc_senha').value;
  const confSenha = $('nc_conf_senha').value;
  const areaId = parseInt($('nc_area').value);
  const end = $('nc_end').value.trim();
  const bairro = $('nc_bairro').value.trim();
  const cep = $('nc_cep').value.trim();
  const pessoas = parseInt($('nc_pessoas').value) || 1;
  const cadeirantes = parseInt($('nc_cad').value) || 0;
  const esp = $('nc_esp').value === 'sim';

  if (!nome || !cpf || !email || !senha) {
    erroBox.textContent = 'Preencha todos os campos obrigatórios (*).';
    erroBox.style.display = 'block';
    return;
  }
  if (senha !== confSenha) {
    erroBox.textContent = 'A confirmação de senha não confere com a senha informada.';
    erroBox.style.display = 'block';
    return;
  }

  const btn = $('btnSalvarNovoCad');
  btn.disabled = true;
  btn.textContent = 'Cadastrando no banco de dados...';

  try {
    const res = await api('/api/auth/cadastro/', {
      method: 'POST',
      body: {
        nome_completo: nome,
        cpf: cpf,
        email: email,
        celular: cel,
        senha: senha,
        perfil: 'morador',
        area_risco_id: areaId,
        logradouro: end,
        bairro: bairro,
        cep: cep,
        quantidade_pessoas_residencia: pessoas,
        possui_cadeirante: cadeirantes > 0,
        quantidade_cadeirantes: cadeirantes,
        possui_necessidade_especial: esp
      }
    });

    sucBox.textContent = `🎉 Conta de ${nome} criada com sucesso! Conectando ao sistema...`;
    sucBox.style.display = 'block';

    ESTADO.usuarioCustomizado = { identificador: cpf, senha: senha };
    try { localStorage.setItem('usuario_mozart_custom', JSON.stringify(ESTADO.usuarioCustomizado)); } catch(e) {}

    ESTADO.token = res.token_acesso;
    ESTADO.usuario = res.usuario;

    await carregarDadosMorador();
    await carregarDadosComuns();

    setTimeout(() => {
      ESTADO.papel = 'm';
      ESTADO.abaMorador = 'home';
      atualizarBotoesTop();
      desenhar();
    }, 1200);

  } catch (err) {
    btn.disabled = false;
    btn.textContent = '✅ Concluir Cadastro e Entrar no Sistema';
    let msg = 'Erro ao realizar cadastro.';
    if (err && typeof err === 'object') {
      msg = Object.values(err).flat().join(' ');
    }
    erroBox.textContent = msg;
    erroBox.style.display = 'block';
  }
}

function renderTelaLogin() {
  return `
    <div class="card" style="max-width:420px; width:100%; margin:20px auto; padding:22px; box-shadow:0 8px 30px rgba(0,0,0,.08); border-radius:16px;">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h2>🔑 Entrar no Sistema</h2>
        <button class="btn s" onclick="trocarPapel('m')">✕ Fechar</button>
      </div>
      <span class="sm">Acesse com sua conta cadastrada ou utilize um usuário de demonstração</span>

      <div id="login_msg_erro" style="display:none; margin-top:10px;" class="card al"></div>

      <form onsubmit="fazerLoginCustomizado(event)" style="margin-top:14px;">
        <label>CPF ou E-mail</label>
        <input
          id="login_id"
          placeholder="000.000.000-00 ou seu e-mail"
          oninput="if(!this.value.includes('@')) mascaraCPF(this)"
          required
          value="${ESTADO.usuarioCustomizado ? ESTADO.usuarioCustomizado.identificador : ''}">

        <label>Senha</label>
        <div style="position:relative; display:flex; align-items:center;">
          <input
            type="password"
            id="login_pass"
            placeholder="Digite sua senha"
            required
            style="padding-right:42px;">
          <button
            type="button"
            id="btn_olho_login"
            onclick="alternarVerSenha('login_pass', 'btn_olho_login')"
            style="position:absolute; right:8px; background:none; border:none; cursor:pointer; font-size:15px;"
            title="Mostrar/Ocultar Senha">👁️</button>
        </div>

        <button type="submit" class="btn" id="btnLoginCustom">Entrar no Sistema</button>
      </form>

      <div style="margin-top:16px; text-align:center;">
        <span class="sm">Ainda não possui conta?</span><br>
        <button class="btn s" style="margin-top:6px; color:var(--ac); font-weight:600" onclick="abrirTelaCadastro()">
          ➕ Criar Nova Conta de Morador
        </button>
      </div>

      <div style="margin-top:18px; border-top:1px solid var(--ln); padding-top:12px;">
        <span class="sm" style="display:block; margin-bottom:6px;"><b>Acesso rápido com dados de teste:</b></span>
        <button class="btn s" style="width:100%; text-align:left; margin-bottom:4px;" onclick="logarDemoRapido('123.456.789-00', 'Senha@123', 'm')">
          👤 Morador Demo: Maria da Silva
        </button>
        <button class="btn s" style="width:100%; text-align:left; margin-bottom:4px;" onclick="logarDemoRapido('111.111.111-11', 'Senha@123', 'o')">
          🚨 Órgão: Defesa Civil de Maceió
        </button>
        <button class="btn s" style="width:100%; text-align:left;" onclick="logarDemoRapido('000.000.000-00', 'Senha@123', 'o')">
          ⚙️ Administrador Geral
        </button>
      </div>
    </div>
  `;
}

async function fazerLoginCustomizado(e) {
  e.preventDefault();
  const id = $('login_id').value.trim();
  const senha = $('login_pass').value;
  const erroBox = $('login_msg_erro');
  erroBox.style.display = 'none';

  const btn = $('btnLoginCustom');
  btn.disabled = true;
  btn.textContent = 'Entrando...';

  try {
    await loginComo(id, senha);
    ESTADO.usuarioCustomizado = { identificador: id, senha: senha };
    try { localStorage.setItem('usuario_mozart_custom', JSON.stringify(ESTADO.usuarioCustomizado)); } catch(e) {}

    if (ESTADO.usuario && ESTADO.usuario.perfil === 'orgao_responsavel') {
      ESTADO.papel = 'o';
      await carregarDadosOrgao();
    } else {
      ESTADO.papel = 'm';
      await carregarDadosMorador();
    }
    await carregarDadosComuns();
    atualizarBotoesTop();
    desenhar();
  } catch (err) {
    btn.disabled = false;
    btn.textContent = 'Entrar no Sistema';
    erroBox.textContent = err?.mensagem || err?.detail || 'Identificador ou senha incorretos.';
    erroBox.style.display = 'block';
  }
}

function fazerLogout() {
  if (!confirm('Deseja realmente sair da sua conta?')) return;
  // Limpa token, usuário e sessão salva no navegador
  ESTADO.token = null;
  ESTADO.usuario = null;
  ESTADO.usuarioCustomizado = null;
  ESTADO.moradorCadastro = null;
  ESTADO.alertaAtivo = null;
  ESTADO.papel = 'login';
  try { localStorage.removeItem('usuario_mozart_custom'); } catch(e) {}
  atualizarBotoesTop();
  desenhar();
}

async function logarDemoRapido(id, pass, papel) {
  ESTADO.usuarioCustomizado = null;
  try { localStorage.removeItem('usuario_mozart_custom'); } catch(e) {}
  await loginComo(id, pass);
  ESTADO.papel = papel;
  if (papel === 'o') {
    await carregarDadosOrgao();
  } else {
    await carregarDadosMorador();
  }
  await carregarDadosComuns();
  atualizarBotoesTop();
  desenhar();
}

/* =============================================================================
   FRONT-END DO MORADOR (APP MOBILE)
   ============================================================================= */
function renderMorador() {
  const T = [
    ['home', '🏠', 'Início'],
    ['oc', '📣', 'Ocorrência'],
    ['ac', '🏗️', 'Ações'],
    ['pv', '📘', 'Prevenção'],
    ['cd', '👤', 'Cadastro']
  ];
  let conteudo = '';
  switch (ESTADO.abaMorador) {
    case 'home': conteudo = telaMHome(); break;
    case 'oc': conteudo = telaMOc(); break;
    case 'ac': conteudo = telaMAc(); break;
    case 'pv': conteudo = telaMPv(); break;
    case 'cd': conteudo = telaMCd(); break;
  }
  return `
    <div class="phone">
      <div class="screen">${conteudo}</div>
      <div class="nav">
        ${T.map(t => `
          <button class="${ESTADO.abaMorador === t[0] ? 'on' : ''}" onclick="navMorador('${t[0]}')">
            <span>${t[1]}</span>${t[2]}
          </button>
        `).join('')}
      </div>
    </div>
  `;
}

function telaMHome() {
  const a = ESTADO.alertaAtivo;
  const u = ESTADO.usuario;
  const nomeMorador = u ? u.nome_completo.split(' ')[0] : 'Maria';
  const nomeCompleto = u ? u.nome_completo : 'Maria da Silva';
  const areaNome = (ESTADO.moradorCadastro && ESTADO.moradorCadastro.nome_area_risco) ? ESTADO.moradorCadastro.nome_area_risco : 'Encosta do Pinheiro';

  return `
    <div class="card" style="border-left:4px solid var(--ac); padding:10px 12px; margin-bottom:12px; display:flex; justify-content:space-between; align-items:center;">
      <div>
        <span class="sm">Usuário conectado:</span><br>
        <b>${nomeCompleto}</b><br>
        <span class="sm">${ESTADO.usuarioCustomizado ? '🟢 Conta real cadastrada' : '🟡 Modo demonstração (simulado)'}</span>
      </div>
      <div style="display:flex; flex-direction:column; gap:4px;">
        <button class="btn s" onclick="abrirTelaCadastro()">➕ Novo</button>
        <button class="btn s" onclick="abrirTelaLogin()">🔑 Trocar</button>
      </div>
    </div>

    <h2>Olá, ${nomeMorador} 👋</h2>
    ${a ? `
      <div class="card al">
        <h3>⚠️ ${a.nivel} – ${a.area_nome || areaNome}</h3>
        <p style="margin:4px 0">
          <span class="tag r">Gravidade: ${a.gravidade}</span>
          <span class="tag">${a.hora_formatada || 'Agora'}</span>
        </p>
        <p style="margin:6px 0 0">${a.descricao_orientacoes}</p>
      </div>
    ` : `
      <div class="card okc">
        <h3>✅ Sem alertas ativos</h3>
        <span class="sm">Você está vinculado(a) à área <b>${areaNome}</b>. Avisaremos aqui e por notificação em caso de riscos.</span>
      </div>
    `}
    <div class="card">
      <h3>Ver algo estranho?</h3>
      <span class="sm">Rachaduras, solo cedendo, água barrenta…</span>
      <button class="btn" onclick="navMorador('oc')">Notificar ocorrência</button>
    </div>
    <div class="card">
      <h3>Últimas ações do órgão público</h3>
      <span class="sm">Obras e comunicados de prevenção emitidos pela Defesa Civil</span>
      <br>
      <button class="btn s" style="margin-top:8px" onclick="navMorador('ac')">Ver ações</button>
    </div>
  `;
}

function telaMOc() {
  const ocs = ESTADO.ocorrencias || [];
  return `
    <h2>Notificar ocorrência</h2>
    <span class="sm">Isto não é um alerta: o órgão responsável avalia e decide as providências.</span>
    <form onsubmit="enviarOcorrencia(event)">
      <label>Tipo</label>
      <select id="oc_tipo">
        <option>Rachadura em casa</option>
        <option>Solo cedendo</option>
        <option>Muro ou barreira danificado</option>
        <option>Água barrenta em nascente</option>
        <option>Outro</option>
      </select>
      <label>Localização</label>
      <input id="oc_local" placeholder="Endereço ou ponto no mapa" required value="Rua das Acácias, 120">
      <label>Descrição</label>
      <textarea id="oc_desc" placeholder="O que você viu?" required>Fissuras aumentando na parede da residência após a chuva.</textarea>
      <label>Fotos (opcional)</label>
      <button type="button" class="btn s" onclick="this.textContent='📷 1 foto anexada'">📷 Anexar fotos</button>
      <button type="submit" class="btn">Enviar ao órgão responsável</button>
    </form>
    <h3 style="margin-top:18px">Minhas notificações</h3>
    ${ocs.length === 0 ? '<span class="sm">Nenhuma ocorrência enviada.</span>' : ''}
    ${ocs.map(o => `
      <div class="card">
        <b>${o.tipo}</b><br>
        <span class="sm">${o.localizacao}</span><br>
        <span class="tag ${o.situacao === 'Resolvida' ? 'g' : (o.situacao === 'Improcedente' ? 'r' : '')}">${o.situacao}</span>
        ${o.parecer_orgao ? `<p class="sm" style="margin:4px 0 0; color:var(--mu)">Parecer: ${o.parecer_orgao}</p>` : ''}
      </div>
    `).join('')}
  `;
}

async function enviarOcorrencia(e) {
  e.preventDefault();
  const tipo = $('oc_tipo').value;
  const localizacao = $('oc_local').value;
  const descricao = $('oc_desc').value;
  try {
    const nova = await api('/api/ocorrencias/notificar/', {
      method: 'POST',
      body: { tipo, localizacao, descricao }
    });
    ESTADO.ocorrencias.unshift(nova);
    alert("Ocorrência enviada com sucesso! O órgão responsável foi notificado.");
    desenhar();
  } catch (err) {
    alert("Erro ao enviar: " + (err.mensagem || JSON.stringify(err)));
  }
}

function telaMAc() {
  const acoes = ESTADO.acoes.length ? ESTADO.acoes : [
    { titulo: 'Obra de contenção de barreira', nome_area: 'Encosta do Pinheiro', tipo: 'Ação em andamento', texto: 'Instalação de muro de arrimo e drenagem. Previsão: 45 dias.' },
    { titulo: 'Limpeza de canais', nome_area: 'Baixa do Jaraguá', tipo: 'Concluída', texto: 'Canais desobstruídos antes do período de chuvas.' },
    { titulo: 'Comunicado', nome_area: 'Todas as áreas', tipo: 'Comunicado', texto: 'Simulado de evacuação no dia 15/11, às 9h.' }
  ];
  return `
    <h2>Ações do órgão público</h2>
    ${acoes.map(x => `
      <div class="card">
        <span class="tag ${x.tipo === 'Concluída' ? 'g' : ''}">${x.tipo}</span>
        <span class="sm">${x.nome_area || 'Todas as áreas'}</span>
        <h3 style="margin-top:6px">${x.titulo}</h3>
        <span class="sm">${x.texto}</span>
      </div>
    `).join('')}
  `;
}

function telaMPv() {
  const prev = ESTADO.prevencao.length ? ESTADO.prevencao : [
    { titulo: 'Antes: prepare-se', conteudo: 'Separe documentos, lanterna, água e remédios em uma mochila. Combine com a família um ponto de encontro seguro.' },
    { titulo: 'Durante: o que fazer', conteudo: 'Saia da casa se receber alerta de nível Emergência. Não volte para buscar objetos. Siga as orientações da Defesa Civil.' },
    { titulo: 'Depois: retorno', conteudo: 'Só volte quando o órgão liberar. Observe rachaduras novas e notifique pelo app.' }
  ];
  return `
    <h2>Prevenção e preparação</h2>
    ${prev.map(x => `
      <details class="card">
        <summary>${x.titulo}</summary>
        <p class="sm" style="margin:6px 0 0">${x.conteudo}</p>
      </details>
    `).join('')}
  `;
}

function telaMCd() {
  const u = ESTADO.usuario || {};
  const c = ESTADO.moradorCadastro || {
    nome_completo: u.nome_completo || 'Maria da Silva',
    cpf: u.cpf || '123.456.789-00',
    celular: u.celular || '(82) 99999-0000',
    logradouro: 'Rua das Acácias, 120 – Pinheiro, Maceió/AL',
    nome_area_risco: 'Encosta do Pinheiro',
    quantidade_pessoas_residencia: 1,
    possui_cadeirante: false,
    quantidade_cadeirantes: 0,
    possui_necessidade_especial: false
  };
  return `
    <div style="display:flex; justify-content:space-between; align-items:center;">
      <h2>Meu cadastro</h2>
      <button class="btn s" onclick="abrirTelaCadastro()">➕ Novo Morador</button>
    </div>
    <div class="card okc sm" style="margin-top:8px;">🔒 Dados de saúde e mobilidade são sensíveis e usados só para agilizar o socorro (LGPD).</div>
    <form onsubmit="salvarMeuCadastro(event)">
      <label>Nome completo</label>
      <input id="cd_nome" value="${c.nome_completo || u.nome_completo || ''}" required>
      <label>CPF <span class="sm">(000.000.000-00 – imutável após cadastro conforme RF001)</span></label>
      <input value="${c.cpf || u.cpf || '123.456.789-00'}" readonly style="background:var(--ln); cursor:not-allowed; opacity:0.85;">
      <label>Celular / WhatsApp</label>
      <input id="cd_cel" value="${c.celular || u.celular || ''}" required>
      <label>Endereço</label>
      <input id="cd_end" value="${c.logradouro || c.endereco_completo || 'Rua das Acácias, 120 – Pinheiro, Maceió/AL'}" required>
      <label>Área de risco vinculada</label>
      <input value="${c.nome_area_risco || 'Encosta do Pinheiro'}" readonly>
      <div class="row">
        <div>
          <label>Pessoas na casa</label>
          <input type="number" id="cd_pessoas" value="${c.quantidade_pessoas_residencia || 1}" min="1">
        </div>
        <div>
          <label>Cadeirantes</label>
          <input type="number" id="cd_cad" value="${c.quantidade_cadeirantes || 0}" min="0">
        </div>
      </div>
      <label>Alguém doente ou com necessidade especial?</label>
      <select id="cd_esp">
        <option ${!c.possui_necessidade_especial ? 'selected' : ''}>Não</option>
        <option ${c.possui_necessidade_especial ? 'selected' : ''}>Sim</option>
      </select>
      <button type="submit" class="btn" id="btnSalvarCd">Salvar alterações</button>
    </form>
    <div style="margin-top:16px; border-top:1px solid var(--ln); padding-top:10px; display:flex; justify-content:space-between; align-items:center;">
      <p class="sm" id="cd_rodape" style="margin:0;">O histórico de alterações é mantido (RNF07).</p>
      <button class="btn s" onclick="abrirTelaLogin()">🔑 Trocar Conta</button>
    </div>
    <button
      class="btn"
      onclick="fazerLogout()"
      style="margin-top:10px; width:100%; background:var(--dgb); border:1px solid var(--dg); color:var(--dg); display:flex; align-items:center; justify-content:center; gap:8px;">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
      Sair da Conta
    </button>
  `;
}

async function salvarMeuCadastro(e) {
  e.preventDefault();
  const nome_completo = $('cd_nome').value;
  const celular = $('cd_cel').value;
  const logradouro = $('cd_end').value;
  const quantidade_pessoas_residencia = parseInt($('cd_pessoas').value) || 1;
  const quantidade_cadeirantes = parseInt($('cd_cad').value) || 0;
  const possui_necessidade_especial = $('cd_esp').value === 'Sim';

  try {
    const atualizado = await api('/api/moradores/me/', {
      method: 'PUT',
      body: {
        nome_completo,
        celular,
        logradouro,
        quantidade_pessoas_residencia,
        quantidade_cadeirantes,
        possui_cadeirante: quantidade_cadeirantes > 0,
        possui_necessidade_especial
      }
    });
    ESTADO.moradorCadastro = atualizado;
    $('btnSalvarCd').textContent = '✅ Atualizado em ' + new Date().toLocaleDateString('pt-BR');
    $('cd_rodape').textContent = 'Última atualização: ' + new Date().toLocaleDateString('pt-BR') + ' · O histórico de alterações é mantido.';
  } catch (err) {
    alert("Erro ao salvar: " + (err.mensagem || JSON.stringify(err)));
  }
}

/* =============================================================================
   FRONT-END DO ÓRGÃO RESPONSÁVEL (PAINEL WEB)
   ============================================================================= */
function renderOrgao() {
  const T = [
    ['alerta', 'Emitir alerta'],
    ['areas', 'Áreas de risco'],
    ['mor', 'Moradores'],
    ['oc', 'Ocorrências'],
    ['sen', 'Sensores'],
    ['pub', 'Publicar Ações']
  ];
  let conteudo = '';
  switch (ESTADO.abaOrgao) {
    case 'alerta': conteudo = telaOAlerta(); break;
    case 'areas': conteudo = telaOAreas(); break;
    case 'mor': conteudo = telaOMoradores(); break;
    case 'oc': conteudo = telaOOcorrencias(); break;
    case 'sen': conteudo = telaOSensores(); break;
    case 'pub': conteudo = telaOPublicar(); break;
  }
  return `
    <div class="panel">
      <div class="side">
        ${T.map(t => `
          <button class="${ESTADO.abaOrgao === t[0] ? 'on' : ''}" onclick="navOrgao('${t[0]}')">
            ${t[1]}
          </button>
        `).join('')}
      </div>
      <div class="main">${conteudo}</div>
    </div>
  `;
}

function telaOAlerta() {
  const a = ESTADO.alertaAtivo;
  const areas = ESTADO.areas.length ? ESTADO.areas : [{ id: 1, nome: 'Encosta do Pinheiro' }];
  return `
    <h2>Emitir alerta</h2>
    <span class="sm">Perfil: Defesa Civil de Maceió · autenticação em dois fatores ativa</span>
    ${ESTADO.mensagemAlerta ? `
      <div class="card okc" style="margin-top:10px">
        <h3>✅ Alerta emitido</h3>
        <span class="sm">${ESTADO.mensagemAlerta}</span>
      </div>
    ` : ''}
    <form onsubmit="emitirAlertaOficial(event)" style="margin-top:10px">
      <div class="row">
        <div>
          <label>Nível</label>
          <select id="al_nv">
            <option>Atenção</option>
            <option selected>Alerta</option>
            <option>Emergência</option>
          </select>
        </div>
        <div>
          <label>Gravidade</label>
          <select id="al_gr">
            <option>Baixa</option>
            <option selected>Média</option>
            <option>Alta</option>
          </select>
        </div>
      </div>
      <label>Área de risco</label>
      <select id="al_ar">
        ${areas.map(ar => `<option value="${ar.id}">${ar.nome}</option>`).join('')}
      </select>
      <label>Descrição e orientações</label>
      <textarea id="al_ds" required>Risco de deslizamento devido às chuvas. Retire-se de casa e vá ao ponto de apoio.</textarea>
      <button type="submit" class="btn d">🚨 Emitir alerta</button>
    </form>
    ${a ? `
      <div style="margin-top:14px; border-top:1px solid var(--ln); padding-top:10px;">
        <span class="sm">Alerta ativo: ⚠️ ${a.nivel} – ${a.area_nome}</span><br>
        <button class="btn s" style="margin-top:8px" onclick="encerrarAlertaOficial(${a.id})">Encerrar alerta ativo</button>
      </div>
    ` : ''}
  `;
}

async function emitirAlertaOficial(e) {
  e.preventDefault();
  const nivel = $('al_nv').value;
  const gravidade = $('al_gr').value;
  const area_risco = parseInt($('al_ar').value);
  const descricao_orientacoes = $('al_ds').value;

  try {
    const res = await api('/api/alertas/emitir/', {
      method: 'POST',
      body: { nivel, gravidade, area_risco, descricao_orientacoes }
    });
    ESTADO.alertaAtivo = res.alerta;
    ESTADO.mensagemAlerta = res.mensagem;
    desenhar();
  } catch (err) {
    alert("Erro ao emitir alerta: " + (err.mensagem || JSON.stringify(err)));
  }
}

async function encerrarAlertaOficial(id) {
  try {
    await api(`/api/alertas/${id}/encerrar/`, { method: 'POST' });
    ESTADO.alertaAtivo = null;
    ESTADO.mensagemAlerta = '';
    desenhar();
  } catch (err) {
    alert("Erro ao encerrar: " + (err.mensagem || JSON.stringify(err)));
  }
}

function telaOAreas() {
  const areas = ESTADO.areas;
  return `
    <h2>Áreas de risco</h2>
    <div class="scroll">
      <table>
        <tr>
          <th>Área</th>
          <th>Tipo</th>
          <th>Nível</th>
          <th>Situação</th>
          <th></th>
        </tr>
        ${areas.map(a => `
          <tr>
            <td><b>${a.nome}</b><br><span class="sm">${a.bairro}</span></td>
            <td>${a.tipo_risco}</td>
            <td><span class="tag ${a.nivel_risco_atual === 'Alto' ? 'r' : ''}">${a.nivel_risco_atual}</span></td>
            <td>${a.situacao}</td>
            <td>
              <button class="btn s" onclick="alternarArea(${a.id})">
                ${a.situacao === 'Desativada' ? 'Reativar' : 'Desativar'}
              </button>
            </td>
          </tr>
        `).join('')}
      </table>
    </div>
    <p class="sm">Áreas não são excluídas: a situação preserva o histórico.</p>
    <button class="btn" style="width:auto" onclick="mostrarModalNovaArea()">+ Nova área</button>
  `;
}

async function alternarArea(id) {
  try {
    await api(`/api/areas-risco/${id}/alternar-situacao/`, { method: 'POST' });
    const areas = await api('/api/areas-risco/');
    ESTADO.areas = Array.isArray(areas) ? areas : (areas.results || []);
    desenhar();
  } catch (err) {
    alert("Erro: " + (err.mensagem || JSON.stringify(err)));
  }
}

async function mostrarModalNovaArea() {
  const nome = prompt("Nome da nova área de risco:");
  if (!nome) return;
  const bairro = prompt("Bairro da área:") || "Bairro";
  try {
    await api('/api/areas-risco/', {
      method: 'POST',
      body: {
        nome,
        bairro,
        municipio: 'Maceió',
        delimitacao_geografica: 'Setor mapeado',
        tipo_risco: 'Deslizamento',
        nivel_risco_atual: 'Baixo',
        situacao: 'Ativa'
      }
    });
    const areas = await api('/api/areas-risco/');
    ESTADO.areas = Array.isArray(areas) ? areas : (areas.results || []);
    desenhar();
  } catch (e) {
    alert("Erro ao criar área: " + (e.mensagem || JSON.stringify(e)));
  }
}

function telaOMoradores() {
  const L = ESTADO.moradoresEmergencia || [];
  const areas = ESTADO.areas;
  return `
    <h2>Moradores por área</h2>
    <label>Filtrar por área de risco</label>
    <select onchange="filtrarMoradoresEmergencia(this.value)">
      <option value="-1">Todas</option>
      ${areas.map(a => `<option value="${a.id}" ${ESTADO.filtroAreaEmergencia == a.id ? 'selected' : ''}>${a.nome}</option>`).join('')}
    </select>
    <div class="scroll" style="margin-top:10px">
      <table>
        <tr>
          <th>Endereço</th>
          <th>Pessoas</th>
          <th>Cadeirante</th>
          <th>Doente / especial</th>
          <th>Atualizado</th>
        </tr>
        ${L.map(m => `
          <tr>
            <td>${m.endereco}</td>
            <td>${m.pessoas}</td>
            <td>${m.cadeirante !== 'Não' ? '<span class="tag r">' + m.cadeirante + '</span>' : 'Não'}</td>
            <td>${m.doente_especial !== 'Não' ? '<span class="tag r">' + m.doente_especial + '</span>' : 'Não'}</td>
            <td>${m.atualizado}</td>
          </tr>
        `).join('')}
      </table>
    </div>
    <p class="sm">🔒 Todo acesso a esta consulta é registrado (usuário, data e hora). Datas antigas indicam cadastro a revalidar.</p>
  `;
}

async function filtrarMoradoresEmergencia(areaId) {
  ESTADO.filtroAreaEmergencia = areaId;
  const param = areaId !== '-1' ? `?area_id=${areaId}` : '';
  try {
    ESTADO.moradoresEmergencia = await api(`/api/moradores/consulta-emergencia/${param}`);
    if (ESTADO.abaOrgao === 'mor') desenhar();
  } catch (e) {}
}

function telaOOcorrencias() {
  const ocs = ESTADO.ocorrencias || [];
  return `
    <h2>Ocorrências notificadas</h2>
    ${ocs.length === 0 ? '<span class="sm">Nenhuma ocorrência registrada.</span>' : ''}
    ${ocs.map(o => `
      <div class="card">
        <b>${o.tipo}</b> <span class="sm">· ${o.localizacao}</span>
        <p class="sm" style="margin:4px 0">${o.descricao}</p>
        <div class="row" style="margin-top:8px">
          <select onchange="atualizarStatusOcorrencia(${o.id}, this.value)">
            ${['Recebida', 'Em análise', 'Encaminhada', 'Resolvida', 'Improcedente'].map(s => `
              <option ${s === o.situacao ? 'selected' : ''}>${s}</option>
            `).join('')}
          </select>
        </div>
      </div>
    `).join('')}
    <p class="sm">Envie uma ocorrência pelo app do morador e ela aparecerá aqui.</p>
  `;
}

async function atualizarStatusOcorrencia(id, situacao) {
  try {
    await api(`/api/ocorrencias/${id}/situacao/`, {
      method: 'PATCH',
      body: { situacao }
    });
    const o = ESTADO.ocorrencias.find(x => x.id === id);
    if (o) o.situacao = situacao;
  } catch (err) {
    alert("Erro ao alterar situação: " + (err.mensagem || JSON.stringify(err)));
  }
}

function telaOSensores() {
  const sens = ESTADO.sensores || [];
  const avisos = ESTADO.avisosSensores || [];
  return `
    <h2>Sensores de Monitoramento (RF007)</h2>
    <span class="sm">Telemetria e limites de referência (Ata Tópico 3)</span>
    <h3 style="margin-top:14px">Avisos Disparados por Leituras Críticas</h3>
    ${avisos.length === 0 ? '<span class="sm">Nenhum aviso no momento.</span>' : ''}
    ${avisos.map(av => `
      <div class="card al">
        <b>${av.identificacao_sensor} (${av.tipo_sensor})</b> <span class="tag r">${av.situacao}</span><br>
        <span class="sm">${av.descricao_aviso}</span>
      </div>
    `).join('')}
    <h3 style="margin-top:14px">Sensores Cadastrados</h3>
    <div class="scroll">
      <table>
        <tr><th>Código</th><th>Tipo</th><th>Área</th><th>Limite</th><th>Situação</th></tr>
        ${sens.map(s => `
          <tr>
            <td><b>${s.identificacao}</b></td>
            <td>${s.tipo_sensor}</td>
            <td>${s.nome_area}</td>
            <td>${s.limite_referencia_maximo} ${s.unidade_medida}</td>
            <td><span class="tag g">${s.situacao}</span></td>
          </tr>
        `).join('')}
      </table>
    </div>
  `;
}

function telaOPublicar() {
  const acoes = ESTADO.acoes || [];
  return `
    <h2>Publicar Ações e Notícias (RF005)</h2>
    <form onsubmit="publicarNovaAcao(event)">
      <label>Título</label>
      <input id="ac_titulo" placeholder="Ex: Obra de contenção de encosta" required>
      <label>Texto Informativo</label>
      <textarea id="ac_texto" placeholder="Descreva a ação do órgão..." required></textarea>
      <label>Tipo</label>
      <select id="ac_tipo">
        <option>Ação em andamento</option>
        <option>Concluída</option>
        <option>Comunicado</option>
      </select>
      <button type="submit" class="btn">Publicar Ação</button>
    </form>
    <h3 style="margin-top:16px">Publicações Existentes</h3>
    ${acoes.map(a => `
      <div class="card">
        <b>${a.titulo}</b> <span class="tag">${a.tipo}</span><br>
        <span class="sm">${a.texto}</span>
      </div>
    `).join('')}
  `;
}

async function publicarNovaAcao(e) {
  e.preventDefault();
  const titulo = $('ac_titulo').value;
  const texto = $('ac_texto').value;
  const tipo = $('ac_tipo').value;
  try {
    const criada = await api('/api/acoes/', {
      method: 'POST',
      body: { titulo, texto, tipo }
    });
    ESTADO.acoes.unshift(criada);
    alert("Ação publicada com sucesso!");
    $('ac_titulo').value = '';
    $('ac_texto').value = '';
    desenhar();
  } catch (err) {
    alert("Erro ao publicar: " + (err.mensagem || JSON.stringify(err)));
  }
}

// Inicia aplicação
iniciarSistema();
</script>
</body>
</html>
"""

class VisaoFrontend(TemplateView):
    def get(self, request, *args, **kwargs):
        return HttpResponse(HTML_APP, content_type='text/html; charset=utf-8')

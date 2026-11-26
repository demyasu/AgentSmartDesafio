/* Orquestra o fluxo: sobe o laboratório → roda o Cypress → gera o xlsx.
 *
 * Uso:
 *   node scripts/run-lab-tests.js              -> roda os dois modos
 *   node scripts/run-lab-tests.js vulnerable   -> só a falha original
 *   node scripts/run-lab-tests.js fixed        -> só a versão corrigida
 * Ou pelos scripts do package.json: npm run test:lab
 */
const { spawn } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const ROOT = path.resolve(__dirname, '..');
const BASE_URL = 'http://127.0.0.1:5000';
const MODOS_VALIDOS = ['vulnerable', 'fixed'];

function executar(comando, args, envExtra = {}) {
  return new Promise((resolve) => {
    const filho = spawn(comando, args, {
      cwd: ROOT,
      stdio: 'inherit',
      env: { ...process.env, ...envExtra },
    });
    filho.on('error', (erro) => {
      console.error(erro);
      resolve(1);
    });
    filho.on('close', (codigo) => resolve(codigo ?? 1));
  });
}

function encerrarServidor(servidor) {
  if (servidor.exitCode !== null || servidor.signalCode !== null) {
    return Promise.resolve();
  }
  return new Promise((resolve) => {
    const timer = setTimeout(resolve, 2000);
    servidor.once('exit', () => {
      clearTimeout(timer);
      resolve();
    });
    servidor.kill();
  });
}

async function aguardarServidor(tentativas = 60) {
  for (let i = 0; i < tentativas; i += 1) {
    try {
      const resposta = await fetch(`${BASE_URL}/health`);
      if (resposta.ok) return true;
    } catch (_) {
      // Servidor ainda subindo.
    }
    await new Promise((resolve) => setTimeout(resolve, 250));
  }
  return false;
}

function limparEvidenciasDoModo(modo) {
  const pastaScreens = path.join(ROOT, 'evidence', 'screenshots', 'login_lab.cy.js');
  if (fs.existsSync(pastaScreens)) {
    for (const nome of fs.readdirSync(pastaScreens)) {
      if (nome.startsWith('CT-') && nome.includes(`-${modo}`) && nome.endsWith('.png')) {
        fs.rmSync(path.join(pastaScreens, nome), { force: true });
      }
    }
  }
  const pastaVideos = path.join(ROOT, 'evidence', 'videos');
  for (const nome of [`login_lab-${modo}.mp4`, 'login_lab.cy.js.mp4']) {
    fs.rmSync(path.join(pastaVideos, nome), { force: true });
  }
}

async function main() {
  const argumentos = process.argv.slice(2);
  const modos = argumentos.length ? argumentos : MODOS_VALIDOS;
  const invalidos = modos.filter((modo) => !MODOS_VALIDOS.includes(modo));
  if (invalidos.length) {
    console.error(`Modos inválidos: ${invalidos.join(', ')}. Use vulnerable e/ou fixed.`);
    process.exitCode = 1;
    return;
  }

  for (const pasta of ['reports', 'screenshots', 'videos']) {
    fs.mkdirSync(path.join(ROOT, 'evidence', pasta), { recursive: true });
  }

  let falhou = false;
  for (const modo of modos) {
    limparEvidenciasDoModo(modo); // preserva as evidências do outro modo
    console.log(`\n=== Laboratório no modo ${modo} ===`);
    const servidor = spawn('python', ['lab/web_app.py'], {
      cwd: ROOT,
      stdio: 'inherit',
      env: { ...process.env, LAB_MODE: modo },
    });

    const pronto = await aguardarServidor();
    if (!pronto) {
      console.error('O servidor não respondeu em /health. Verifique Flask e a porta 5000.');
      servidor.kill();
      falhou = true;
      continue;
    }

    const codigo = await executar(
      'node',
      [
        'node_modules/cypress/bin/cypress',
        'run',
        '--reporter',
        'junit',
        '--reporter-options',
        `mochaFile=evidence/reports/junit-${modo}.xml,toConsole=true`,
        '--expose',
        `LAB_MODE=${modo}`,
      ],
    );

    const videoPadrao = path.join(ROOT, 'evidence', 'videos', 'login_lab.cy.js.mp4');
    const videoModo = path.join(ROOT, 'evidence', 'videos', `login_lab-${modo}.mp4`);
    if (fs.existsSync(videoPadrao)) {
      fs.renameSync(videoPadrao, videoModo); // evita que o segundo modo sobrescreva o primeiro
    }

    await encerrarServidor(servidor);
    await new Promise((resolve) => setTimeout(resolve, 300));
    if (codigo !== 0) falhou = true;
  }

  const codigoPlanilha = await executar('python', ['scripts/build_xlsx.py']);
  if (codigoPlanilha !== 0) falhou = true;

  process.exitCode = falhou ? 1 : 0;
}

main();

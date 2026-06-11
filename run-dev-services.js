import { spawn } from 'node:child_process';
import { writeFileSync } from 'node:fs';
import { join, resolve } from 'node:path';

const root = resolve('.');

function start(name, command, args, cwd) {
  const child = spawn(command, args, {
    cwd,
    detached: true,
    stdio: 'ignore',
    windowsHide: true,
    shell: false,
  });

  child.unref();
  writeFileSync(join(root, `${name}.pid`), String(child.pid));
  console.log(`${name}=${child.pid}`);
}

start('server', 'D:\\anaconda3\\python.exe', ['main.py'], root);
start(
  'frontend',
  'C:\\Windows\\System32\\cmd.exe',
  ['/c', 'npm.cmd', 'run', 'dev', '--', '--host', '0.0.0.0', '--port', '3000'],
  join(root, 'frontend'),
);

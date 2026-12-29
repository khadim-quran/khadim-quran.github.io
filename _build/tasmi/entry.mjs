// محرك التسميع: Tilawa 3.1 (MIT). البناء: esbuild entry.mjs --bundle --minify --format=esm --alias:onnxruntime-web/all=onnxruntime-web/wasm --outfile=../../tasmi/engine.js  (npm i @tilawa/core@3.1.0 onnxruntime-web@1.30.0). النماذج هي نماذج 3.0 نفسها (v6)
export {createTilawa,prepareMicrophone,cacheStorage} from '@tilawa/core/web';

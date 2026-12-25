// محرك التسميع: Tilawa 3.0 (MIT). البناء: esbuild entry.mjs --bundle --minify --format=esm --alias:onnxruntime-web/all=onnxruntime-web/wasm --outfile=../../tasmi/engine.js  (npm i @tilawa/core@3.0.0 onnxruntime-web@1.30.0)
export {createTilawa,prepareMicrophone,cacheStorage} from '@tilawa/core/web';

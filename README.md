# Capim · Arte 3D de ambiente

[Contrato de produção](CONTRATO.md) · [Lista de 60 peças](60-props.csv) · [Critérios de revisão](REVISAO.md) · [Catálogo de exemplo](catalogo.exemplo.json)

O primeiro pedido é o **piloto de nove peças em uma cena de 8 × 8 m**. Consulte a seção 8 para as dimensões e silhuetas. Confira o resultado na altura da capivara e de cima antes de propor outras variantes.

| Composição da Pedra do Sol R34 | Encontro de terra, grama e pedra |
| --- | --- |
| ![Ilha](referencias/ilha.png) | ![Clareira](referencias/clareira.png) |
| **Planos de pedra e quinas** | **Frondes e portes A, B e C** |
| ![Pedras](referencias/pedras.png) | ![Samambaias](referencias/samambaias.png) |

## Preparação na nuvem

Abra este repositório na branch main. Leia [as instruções do agente](AGENTS.md). Execute `python3 conferir.py` na raiz. A conferência dos arquivos usa apenas a biblioteca padrão do Python. Os modelos e as texturas já estão na pasta referencias, sem depender de downloads ou do computador do autor.

Para produzir e validar a entrega completa, prepare Blender com suporte a glTF e um leitor Three.js. Em ambiente Ubuntu com permissão administrativa e rede durante a configuração, um exemplo de script de preparação é

```bash
set -eu
command -v blender >/dev/null || (apt-get update && apt-get install -y blender)
blender --background --factory-startup --python-exit-code 1 --python-expr "import bpy; bpy.ops.import_scene.gltf(filepath='referencias/Samambaia-A.glb'); print(bpy.app.version_string)"
npm install --no-save --package-lock=false three
node --input-type=module -e "import 'three/addons/loaders/GLTFLoader.js'"
python3 conferir.py
```

A configuração depende das permissões e dos pacotes do ambiente. Importar o carregador verifica a instalação. A validação dos arquivos exportados ainda exige abrir os GLBs e conferir os renders. Nenhuma credencial do projeto principal é necessária.

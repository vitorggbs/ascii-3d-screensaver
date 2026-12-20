# ASCII 3D Screensaver


Um screensaver simples feito em Python que carrega arquivos `.obj` e renderiza o modelo 3D girando em arte ASCII dentro de uma janela 800x600, com relógio no canto da tela.

## Como funciona

- Ao abrir a janela, um botão permite escolher qualquer arquivo `.obj` do computador.
- O script lê os vértices (`v`) do modelo, centraliza no meio da tela e ajusta a escala automaticamente.
- A cada frame, aplica rotação nos eixos X e Y e projeta os pontos 3D em uma grade 2D.
- Um *z-buffer* garante que a parte da frente do objeto tampe a parte de trás.
- A profundidade de cada ponto define o caractere ASCII usado (`.,-~:;=!*#$@`), criando efeito de luz e sombra.

![demo](demo.gif)

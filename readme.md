# Umbriel Configuration

Configuração modular do compositor **Umbriel** no **Arch Linux**, dividida por responsabilidade em `conf.d/` e com overrides locais em `conf.d/local.toml` (fora do controle de versão).

## Estrutura

```text
config.toml
conf.d/
├── appearance.toml   # Aparência geral, blur e barra de título
├── input.toml        # Entrada e foco
├── keybinds.toml     # Atalhos de teclado e mouse
├── layout.toml       # Organização de workspaces e janelas
├── rules.toml        # Regras de janelas e camadas
└── local.toml        # Ajustes locais e testes (ignorado pelo Git)
```

## Monitor e sessão

- **Saída principal:** `DP-3` (`3440x1440@159.962`, `scale = 1.0`, `vrr = "disabled"`, `hdr = "off"`, `sdr_transfer = "gamma22"`, `color_profile = "edid"`, `sdr_gamut = "srgb"`).
- **Autostart:** exportação de variáveis para o `systemd`/Wayland, agente do `polkit-gnome` e inicialização do `noctalia`.
- **Hot corners:** canto superior esquerdo (`hot_corners.top_left`) acionando `overview-open` após `500 ms`.

## Regras e aparência

- `conf.d/appearance.toml`: `[appearance.blur]` (`radius = 0`) e `[appearance.title_bar]` (`mode = "off"`).
- `conf.d/rules.toml`: regras de `blur` para janelas e camadas do Noctalia, tamanho flutuante padrão para o `kitty` (`960x600`) e cores de borda por estado de foco (`#5e0d51` / `#333333FF`).
- `conf.d/local.toml`: incluído via `[include.optional]` para experimentos sem alterar os arquivos base.

## Uso e manutenção

```bash
umbriel config validate && umbriel msg config-reload
umbriel effects
umbriel windows --json
```
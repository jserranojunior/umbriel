# Umbriel Configuration (Arch Linux)

Configuração modular do compositor **Umbriel** no **Arch Linux**, estruturada em `/opt/umbriel/conf/` e espelhada/carregada a partir de `~/.config/umbriel/config.toml`, com overrides locais isolados em `conf.d/local.toml` (ignorados pelo Git).

## Estrutura

```text
config.toml
conf.d/
├── appearance.toml   # Blur e barra de título
├── input.toml        # Comportamento de entrada e foco ([input.focus])
├── keybinds.toml     # Atalhos (foco, scratchpad, tabs, movimento)
├── layout.toml       # Layout do compositor
├── rules.toml        # Regras de janela e camada (Noctalia, Kitty, bordas)
└── local.toml        # Overrides locais e testes de efeitos (gitignored)
```

## Monitor e sessão

- **Saída principal:** `DP-3` (`3440x1440@159.962`, `scale = 1.0`, `vrr = "disabled"`, `hdr = "off"`, `sdr_transfer = "gamma22"`, `color_profile = "edid"`, `sdr_gamut = "srgb"`).
- **Autostart:** integração com `systemd`/`WAYLAND_DISPLAY`, `polkit-gnome-authentication-agent-1` e `noctalia`.
- **Hot corners:** canto superior esquerdo (`hot_corners.top_left`) configurado para `overview-open` com atraso de `500 ms`.

## Efeitos e bordas (GLSL)

Os shaders empacotados ficam em `/usr/share/umbriel/effects/` e exigem inclusão explícita dos respectivos `effect.toml` antes de referenciá-los.

- **Animações testadas:** `reveal` em `[animation.windows_in]` (e opcionalmente em `[animation.windows_out]`), além de `squash` para movimentação/arraste.
- **Bordas:** `pulse` (funciona sem alimentador externo) e `audio` (compila, mas depende de feed externo de espectro de 64 bandas para reagir ao som).
- **Outros presets disponíveis no pacote:** `workspace_wipe`, `glow`, `trail`, `trail-path`, `vignette` e `scanlines`.

### Exemplo em `conf.d/local.toml`

Não duplique a tabela `[include]` se ela já estiver definida no `config.toml` principal; mantenha os testes de override no arquivo local:

```toml
[animation.windows_in]
effect = "reveal"

[effects]
border = "pulse"
border_unfocused = false
```

## Comportamento de foco e janelas sem foco

- Em `conf.d/rules.toml`, as cores de borda estão definidas com `border_color_focused = "#5e0d51"` e `border_color_unfocused = "#333333FF"`.
- Com *focus-follows-mouse* ativo, trocar o ponteiro entre janelas altera o foco e o estado visual da borda/efeito.
- Não há regras de opacidade (`opacity`) ou `[animation.dim_unfocused]` ativas nos arquivos de configuração rastreados; caso o interior de uma janela específica fique acinzentado fora do foco, vale isolar entre estado do compositor e tema/CSS do próprio aplicativo.

## Validação e recarga

```bash
umbriel config validate && umbriel msg config-reload
umbriel effects
umbriel windows --json
```
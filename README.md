# Site da Socium (socium-sf.com)

Cópia estática do WordPress que servia o socium-sf.com até 17/12/2026, publicada pelo GitHub Pages.

- Copiado com `wget --mirror` do site no ar; `ops/preparar.py` devolve os e-mails escondidos pela Cloudflare, deixa os links sem `index.html`, tira os comentários do blog (eram spam) e põe a razão social e o CNPJ no rodapé.
- `ops/conferir.py <pasta>` confere se toda imagem, estilo e script que as páginas usam existe na cópia.
- `ops/absolutos.py <pasta>` lista o que as páginas e scripts pedem por endereço completo (https://socium-sf.com/...) e não está na cópia; as partes de script do Elementor saem do `webpack.runtime.min.js`.
- O www.socium-sf.com vai para o socium-sf.com por duas regras de redirecionamento na Cloudflare.

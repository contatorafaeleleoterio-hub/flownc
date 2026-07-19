import re

input_path = r"c:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\site\LP_v4\LP_v4_nimacao_30_programas\demo-anim-improved.html"
output_path = r"c:\Users\USUARIO\Desktop\Projetos\Sistema_verificador_codigos_cnc\docs\site\LP_v4\LP_v4_nimacao_30_programas\auto-player-30.js"

with open(input_path, 'r', encoding='utf-8') as f:
    html = f.read()

# Extract the content of the script tag with id="auto-player"
match = re.search(r'<script id="auto-player">(.*?)</script>', html, re.DOTALL)
if match:
    script_content = match.group(1)
    
    # We will modify the script to run ONLY Scene 01 (Abertura) and loop back, for now.
    # The original runAutoPlayer is there, we will replace its body.
    
    # Let's find runAutoPlayer using regex
    func_pattern = r'async function runAutoPlayer\(\) \{.*\}'
    
    new_func = """async function runAutoPlayer() {
  while (true) {
    if (isRestarting) isRestarting = false;
    
    // Cena 01: Abertura (2.5s)
    // Estado inicial: tela escura com logotipo (introEl)
    introEl.classList.add('show');
    await wait(2000); // Fica 2s estático
    
    // Renderiza a base por baixo (vazia)
    window.FlowNC.render({
      version: 1,
      screen: 'lote',
      folder: null,
      programs: [],
      edits: [],
      selectedProgramIds: [],
      summary: {},
      modal: null
    });
    
    // Esconder o cursor
    const centerInitX = window.innerWidth / 2;
    const centerInitY = window.innerHeight / 2;
    cursorEl.style.transform = `translate(${centerInitX}px, ${centerInitY}px)`;
    cursorEl.classList.add('hidden');
    hideSubtitle();
    
    // Faz o crossfade revelando a interface
    introEl.classList.remove('show');
    showSubtitle("Uma troca. 30 programas.", 1);
    await wait(2000); // Mostra legenda cart1
    
    showSubtitle("Sem corte e sem truque.", 1);
    await wait(2000);
    
    if (isRestarting) continue;
    
    // Parada temporária após a cena 1
    await wait(3000);
  }
}
"""
    
    # Replace runAutoPlayer in the script content
    script_content = re.sub(r'async function runAutoPlayer\(\) \{.*?\n\}\n', new_func, script_content, flags=re.DOTALL)
    
    with open(output_path, 'w', encoding='utf-8') as out:
        out.write(script_content)
    print("Extracted and modified auto-player-30.js successfully")
else:
    print("auto-player script not found in HTML")

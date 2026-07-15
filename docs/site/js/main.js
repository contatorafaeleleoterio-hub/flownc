document.addEventListener('DOMContentLoaded', () => {

    /* ==========================================================================
       1. Simulador Interativo de G-Code
       ========================================================================== */
    const codeBeforeElement = document.getElementById('code-before');
    const codeAfterElement = document.getElementById('code-after');
    const simActionText = document.getElementById('sim-action-text');
    const switcherButtons = document.querySelectorAll('.switcher-btn');

    const simulatorData = {
        cabecalho: {
            before: `O0001 (PECA_EIXO_12)
G54
T1 M06 (FRESA 10MM)
S2500 M03
G00 X50. Y50. Z10.
M08
G01 Z-5. F800.
X100.
M09
G00 Z100.
M30`,
            action: `
                <div class="acao-badge">REGRA APLICADA</div>
                <p class="acao-text">Inserir bloco abaixo de <strong>G54</strong>:</p>
                <pre class="acao-code-block">G21 G90 G40 G80 G17</pre>
            `,
            after: `O0001 (PECA_EIXO_12)
G54
<span class="highlight-code">G21 G90 G40 G80 G17</span>
T1 M06 (FRESA 10MM)
S2500 M03
G00 X50. Y50. Z10.
M08
G01 Z-5. F800.
X100.
M09
G00 Z100.
M30`
        },
        ferramenta: {
            before: `O0001 (PECA_EIXO_12)
G54
T1 M06 (FRESA 10MM)
S2500 M03
G00 X50. Y50. Z10.
M08
G01 Z-5. F800.
X100.
M09
G00 Z100.
M30`,
            action: `
                <div class="acao-badge">REGRA APLICADA</div>
                <p class="acao-text">Trocar código (<strong>Borda CNC</strong> ativa):</p>
                <pre class="acao-code-block">T1  ⟶  T5</pre>
            `,
            after: `O0001 (PECA_EIXO_12)
G54
<span class="highlight-code">T5</span> M06 (FRESA 10MM)
S2500 M03
G00 X50. Y50. Z10.
M08
G01 Z-5. F800.
X100.
M09
G00 Z100.
M30`
        },
        refrigerante: {
            before: `O0001 (PECA_EIXO_12)
G54
T1 M06 (FRESA 10MM)
S2500 M03
G00 X50. Y50. Z10.
M08
G01 Z-5. F800.
X100.
M09
G00 Z100.
M30`,
            action: `
                <div class="acao-badge">REGRA APLICADA</div>
                <p class="acao-text">Substituir código (<strong>Borda CNC</strong> ativa):</p>
                <pre class="acao-code-block">M08  ⟶  M08 M07</pre>
            `,
            after: `O0001 (PECA_EIXO_12)
G54
T1 M06 (FRESA 10MM)
S2500 M03
G00 X50. Y50. Z10.
<span class="highlight-code">M08 M07</span>
G01 Z-5. F800.
X100.
M09
G00 Z100.
M30`
        }
    };

    function updateSimulator(state) {
        const data = simulatorData[state];
        if (!data) return;

        codeBeforeElement.textContent = data.before;
        simActionText.innerHTML = data.action;
        codeAfterElement.innerHTML = data.after;
    }

    switcherButtons.forEach(button => {
        button.addEventListener('click', () => {
            // Remove active style from all switcher buttons
            switcherButtons.forEach(btn => btn.classList.remove('active'));
            // Add active style to current button
            button.classList.add('active');
            // Update the values in code panels
            const state = button.getAttribute('data-sim-state');
            updateSimulator(state);
        });
    });

    // Auto rotate simulator states in loop every 12 seconds if user is not active on it
    let currentSimIndex = 0;
    const simStates = ['cabecalho', 'ferramenta', 'refrigerante'];
    let simTimer = setInterval(rotateSimulator, 10000);

    function rotateSimulator() {
        currentSimIndex = (currentSimIndex + 1) % simStates.length;
        const nextState = simStates[currentSimIndex];
        
        switcherButtons.forEach(btn => {
            if (btn.getAttribute('data-sim-state') === nextState) {
                btn.classList.add('active');
            } else {
                btn.classList.remove('active');
            }
        });
        updateSimulator(nextState);
    }

    // Reset loop timer if user clicks
    switcherButtons.forEach(button => {
        button.addEventListener('click', () => {
            clearInterval(simTimer);
            currentSimIndex = simStates.indexOf(button.getAttribute('data-sim-state'));
            // Restart timer with 15s delay
            simTimer = setInterval(rotateSimulator, 15000);
        });
    });


    /* ==========================================================================
       2. FAQ Accordion (Sanfona)
       ========================================================================== */
    const faqQuestions = document.querySelectorAll('.faq-question');

    faqQuestions.forEach(question => {
        question.addEventListener('click', () => {
            const currentItem = question.parentElement;
            const isOpen = currentItem.classList.contains('active');

            // Close all other FAQ items
            document.querySelectorAll('.faq-item').forEach(item => {
                item.classList.remove('active');
            });

            // Toggle current FAQ item
            if (!isOpen) {
                currentItem.classList.add('active');
            }
        });
    });


    /* ==========================================================================
       3. Alternador de Preços (Toggle Mensal/Anual)
       ========================================================================== */
    const priceToggleBtn = document.getElementById('price-toggle');
    const labelMensal = document.getElementById('label-mensal');
    const labelAnual = document.getElementById('label-anual');
    const pricePro = document.getElementById('price-pro');
    const priceShop = document.getElementById('price-shop');
    const billingInfoPro = document.getElementById('billing-info-pro');
    const billingInfoShop = document.getElementById('billing-info-shop');

    labelMensal.classList.add('active'); // Inicializa como mensal

    priceToggleBtn.addEventListener('click', () => {
        const isYearly = priceToggleBtn.classList.toggle('active');
        
        if (isYearly) {
            labelMensal.classList.remove('active');
            labelAnual.classList.add('active');
            
            // Altera valores para anual
            pricePro.textContent = pricePro.getAttribute('data-yearly');
            priceShop.textContent = priceShop.getAttribute('data-yearly');
            
            billingInfoPro.textContent = 'Cobrado anualmente (R$ 564/ano)';
            billingInfoShop.textContent = 'Cobrado anualmente (R$ 1.428/ano)';
        } else {
            labelAnual.classList.remove('active');
            labelMensal.classList.add('active');
            
            // Altera valores para mensal
            pricePro.textContent = pricePro.getAttribute('data-monthly');
            priceShop.textContent = priceShop.getAttribute('data-monthly');
            
            billingInfoPro.textContent = 'Cobrado mensalmente';
            billingInfoShop.textContent = 'Cobrado mensalmente';
        }
    });


    /* ==========================================================================
       4. Formulários de Captura e Validação Regex
       ========================================================================== */
    
    // Validação de E-mail simples
    function validateEmail(email) {
        const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return regex.test(email);
    }

    // Formulário do Footer
    const leadForm = document.getElementById('lead-capture-form');
    const formFeedback = document.getElementById('form-feedback-message');

    if (leadForm) {
        leadForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            const nameInput = document.getElementById('lead-name');
            const emailInput = document.getElementById('lead-email');
            
            formFeedback.textContent = '';
            formFeedback.className = 'form-feedback';

            if (!nameInput.value.trim()) {
                formFeedback.textContent = 'Por favor, insira o seu nome.';
                formFeedback.classList.add('error');
                nameInput.focus();
                return;
            }

            if (!emailInput.value.trim() || !validateEmail(emailInput.value)) {
                formFeedback.textContent = 'Por favor, insira um e-mail válido.';
                formFeedback.classList.add('error');
                emailInput.focus();
                return;
            }

            // Simulação de envio com sucesso
            formFeedback.textContent = '✓ Inscrição realizada com sucesso! Obrigado.';
            formFeedback.classList.add('success');
            
            // Limpa campos
            nameInput.value = '';
            emailInput.value = '';
        });
    }

    // Formulário do Modal
    const modalForm = document.getElementById('modal-download-form');
    const modalFeedback = document.getElementById('modal-feedback-message');
    const modalOverlay = document.getElementById('download-modal');

    if (modalForm) {
        modalForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            const modalName = document.getElementById('modal-name');
            const modalEmail = document.getElementById('modal-email');
            const modalCompany = document.getElementById('modal-company');
            
            modalFeedback.textContent = '';
            modalFeedback.className = 'form-feedback';

            if (!modalName.value.trim()) {
                modalFeedback.textContent = 'Por favor, insira o seu nome.';
                modalFeedback.classList.add('error');
                modalName.focus();
                return;
            }

            if (!modalEmail.value.trim() || !validateEmail(modalEmail.value)) {
                modalFeedback.textContent = 'Por favor, insira um e-mail corporativo válido.';
                modalFeedback.classList.add('error');
                modalEmail.focus();
                return;
            }

            if (!modalCompany.value.trim()) {
                modalFeedback.textContent = 'Por favor, insira o nome da sua empresa.';
                modalFeedback.classList.add('error');
                modalCompany.focus();
                return;
            }

            // Simulação de sucesso de download
            modalFeedback.textContent = '✓ Link de download enviado para o seu e-mail!';
            modalFeedback.className = 'form-feedback success';
            modalFeedback.style.marginTop = '12px';
            modalFeedback.style.textAlign = 'center';

            // Salva dados no localStorage para simulação de lead coletado
            const leadData = {
                name: modalName.value,
                email: modalEmail.value,
                company: modalCompany.value,
                date: new Date().toISOString()
            };
            localStorage.setItem('flow_nc_lead', JSON.stringify(leadData));

            // Limpa campos e fecha modal após delay
            setTimeout(() => {
                modalName.value = '';
                modalEmail.value = '';
                modalCompany.value = '';
                modalFeedback.textContent = '';
                // Fecha o modal limpando o hash da url
                window.location.hash = '';
            }, 3000);
        });
    }
});

## ADDED Requirements

### Requirement: HTML Structure and SEO
The landing page SHALL use semantic HTML5 elements and contain all relevant SEO meta tags, including title, description, and Open Graph tags.

#### Scenario: Page load and title verification
- **WHEN** the browser loads site/index.html
- **THEN** the page title is "FlowNC - Edição Segura de G-code em Lote para CNC" and meta description is present.

### Requirement: Design Tokens and CSS Styling
The CSS stylesheet SHALL implement the approved "Precisão Laranja" design tokens (fundo claro geral #F7F9FC, slate escuro #2B3A4A para header/hero/footer, e laranja #E85D04 exclusivamente para CTAs primários e badges de edição).

#### Scenario: Visual compliance of CTA
- **WHEN** the CSS is applied to the page
- **THEN** primary CTA buttons have a background of #E85D04 (laranja) and no other decorative elements use this color.

### Requirement: G-Code Interactive Simulator
The page SHALL present a three-panel G-code simulator showing original code, action applied, and corrected code.

#### Scenario: Simulator state transition
- **WHEN** the user interacts with the simulator or the automatic loop runs
- **THEN** the third panel updates to display the G-code with modifications highlighted with a soft green background (#EAF5EA).

### Requirement: FAQ Accordion
The FAQ section SHALL display questions as accordion items, and only one accordion item SHALL be open at any given time.

#### Scenario: Toggle FAQ item
- **WHEN** the user clicks a closed FAQ question
- **THEN** that question expands to show the answer, and the previously open question collapses.

### Requirement: Pricing Plan Toggle
The pricing section SHALL include an interactive billing cycle toggle (monthly/annual) that dynamically updates the pricing strings.

#### Scenario: Toggle billing cycle to annual
- **WHEN** the user clicks the billing toggle to select "Anual"
- **THEN** the prices on all cards are updated to their discounted annual equivalent, showing the old monthly price crossed out.

### Requirement: Footer Lead Capture Form
The footer section SHALL contain a lead capture form that validates the email input, provides feedback, and displays a success message.

#### Scenario: Submit valid email
- **WHEN** the user enters a valid email and submits the form
- **THEN** the form displays a success message "Inscrição realizada com sucesso!" and prevents the default page reload.

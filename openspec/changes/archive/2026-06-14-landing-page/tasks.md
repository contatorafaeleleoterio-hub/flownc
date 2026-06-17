## 1. Setup and Directory Structure

- [x] 1.1 Create the `site/` directory structure and files: `site/index.html`, `site/style.css`, `site/js/main.js`, and `site/assets/`.
- [x] 1.2 Copy or create SVG logos/assets into `site/assets/` representing the FlowNC visual brand.

## 2. HTML Structure and Copywriting

- [x] 2.1 Implement the `<head>` tag in `site/index.html` with full SEO, Open Graph tags, and IBM Plex fonts.
- [x] 2.2 Write the HTML semantic markup for Header, Hero (Fundo Slate Escuro), and Dor vs Solução sections using the approved copywriting.
- [x] 2.3 Write the HTML semantic markup for Benefícios Técnicos, Tabela de Planos, Depoimento, FAQ Accordion, and Footer.

## 3. Design System and CSS Styling

- [x] 3.1 Implement design tokens as CSS variables in `site/style.css` matching `PALETA_PRECISAO_LARANJA.md` (backgrounds, borders, text colors, button styles).
- [x] 3.2 Style the Header (sticky) and Hero section using Flexbox/Grid.
- [x] 3.3 Style the Dor vs Solução comparison table, Benefícios cards, and Tabela de Planos (highlighting the recommended Pro card).
- [x] 3.4 Style the FAQ accordion, Testimonial card, and Footer lead capture form.
- [x] 3.5 Implement responsive media queries for Mobile (<=767px) and Tablet (768px-1199px) viewports.

## 4. JS Interactivity

- [x] 4.1 Implement the three-panel G-code simulator in `site/js/main.js` with transition states and soft green highlights (`#EAF5EA`).
- [x] 4.2 Implement the FAQ accordion logic to ensure only one section is open at a time with smooth transition.
- [x] 4.3 Implement the pricing toggle to swap pricing values on cards between monthly and annual plans (applying a 20% discount).
- [x] 4.4 Implement regex validation on the email form in the footer with dynamic success/error status message.

## 5. Verification and Smoke Testing

- [x] 5.1 Perform manual smoke testing of responsiveness and interactivity on Desktop, Tablet, and Mobile viewports.
- [x] 5.2 Verify that the primary CTA buttons are the only elements utilizing the `#E85D04` orange color theme.

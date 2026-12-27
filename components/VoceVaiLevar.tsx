const itens: [string, string][] = [
  ["Curso Bonecas de Pano:", "R$ 129,00"],
  ["Acesso Vitalício:", "R$ 27,00"],
  ["Suporte VIP no WhatsApp:", "R$ 27,00"],
  ["Grupo VIP:", "R$15,00"],
  ["Atualizações de Novas Aulas:", "R$ 27,00"],
  ["Mini curso Amigurumis:", "R$ 27,00"],
  ["100 Moldes Exclusivos:", "R$ 17,00"],
  ["Planner:", "R$ 15,00"],
  ["Aula + Molde avô Gnomo:", "R$ 15,00"],
  ["Lista de Fornecedores de Materiais:", "R$ 00,00"],
];

export default function VoceVaiLevar() {
  return (
    <section className="levar creme" style={{ marginTop: 30 }}>
      <div className="wrap">
        <h2>VOCÊ VAI LEVAR:</h2>
        <ul>
          {itens.map(([nome, valor]) => (
            <li key={nome}>
              <span>{nome}</span>
              <s>{valor}</s>
            </li>
          ))}
        </ul>
        <div className="total">
          <b>VALOR TOTAL APROXIMADO:</b>
          <s>R$ 267,00</s>
        </div>
      </div>
    </section>
  );
}

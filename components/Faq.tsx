const perguntas: [string, string][] = [
  [
    "Que tipo de curso eu terei acesso?",
    "O curso Bonecas de Pano é um curso on-line, completo em vídeos usando as técnicas, podendo acessar o conteúdo a qualquer momento, seja por celular, tablete ou computador. O seu acesso é vitalício, então você poderá acessar as aulas sempre que quiser.",
  ],
  [
    "Como vou ter acesso ao curso?",
    "O acesso é enviado para o seu E-mail, super simples e prática de acessar. Após a compra, você receberá um link com login e senha no seu e-mail para ter acesso ao curso. E se precisar de alguma ajuda, a nossa equipe dará todo o suporte preciso.",
  ],
  ["Preciso de Máquina de Costura ?", "Não precisa, vamos costuramos a mão mesmo"],
  [
    "Eu nunca tive experiências com Bonecas e nem costura, eu posso fazer o curso?",
    "Claro, pode sim! Esse curso é indicado para todas as pessoas. Principalmente para quem não tem nenhuma experiência. No curso você vai aprender tudo sobre Bonecas e Costura.",
  ],
  ["Por quanto tempo terei acesso?", "Você terá acesso vitalício."],
  ["Quais são as formas de pagamento ?", "Você pode pagar com o cartão de crédito, PIX"],
];

export default function Faq() {
  return (
    <section className="faq">
      <div className="wrap">
        <h2>FAQ</h2>
        <h3>PERGUNTAS FREQUENTES</h3>
        {perguntas.map(([p, r]) => (
          <details key={p}>
            <summary>{p}</summary>
            <p>{r}</p>
          </details>
        ))}
      </div>
    </section>
  );
}

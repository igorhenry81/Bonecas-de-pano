import Image from "next/image";

export default function Garantia() {
  return (
    <section className="garantia">
      <div className="wrap">
        <Image src="/img/selo.webp" alt="Garantia: compra garantida" width={300} height={300} loading="lazy" sizes="240px" />
        <p>
          Fique tranquila! Se não gostar do conteúdo nós devolveremos cada centavo! Se por algum motivo você não gostar do treinamento
          poderá solicitar reembolso total do valor do curso a qualquer momento (dentro do prazo de 30 dias após a compra).
        </p>
      </div>
    </section>
  );
}

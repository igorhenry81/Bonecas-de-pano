import Image from "next/image";

export default function Professora() {
  return (
    <section className="prof creme">
      <div className="wrap">
        <div>
          <h2>
            Tenha Aulas com <mark>uma das Melhores Artesãs do Brasil</mark> Sem Sair de Casa
          </h2>
          <hr />
          <p>Aprenda técnicas novas, se torne uma especialista e encha a sua agenda de encomendas.</p>
        </div>
        <Image src="/img/professora.png" alt="Mariana, professora do curso" width={300} height={300} loading="lazy" sizes="260px" />
      </div>
    </section>
  );
}

import Image from "next/image";

export default function Certificado() {
  return (
    <section className="cert">
      <div className="wrap">
        <div>
          <p>
            Todas as aulas foram pensadas e desenvolvidas de forma minuciosa para que você aprenda tudo e se torne uma verdadeira
            especialista na criação de Bonecas de Pano, mesmo que esteja começando do zero.
          </p>
          <p>Um curso criado exclusivamente para você que deseja transformar sua vida profissional através da arte de confeccionar Bonecas de Pano.</p>
          <p>
            Além de ter acesso exclusivo ao curso, você também está garantindo o seu futuro profissional! Após a conclusão das aulas, poderá
            baixar seu <b>CERTIFICADO</b> diretamente na plataforma.
          </p>
        </div>
        <Image src="/img/certificado.webp" alt="Certificado de conclusão" width={1024} height={724} loading="lazy" sizes="(max-width: 768px) 100vw, 530px" />
        <div className="linha" />
      </div>
    </section>
  );
}

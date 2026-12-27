import Image from "next/image";

const depoimentos = [
  { src: "/img/depo-1.jpeg", w: 472, h: 1024 },
  { src: "/img/depo-2.webp", w: 473, h: 1024 },
  { src: "/img/depo-3.jpeg", w: 473, h: 1024 },
  { src: "/img/depo-4.webp", w: 473, h: 1024 },
  { src: "/img/depo-5.webp", w: 473, h: 1024 },
];

export default function Depoimentos() {
  return (
    <section className="depo">
      <div className="wrap">
        <h2>DEPOIMENTOS</h2>
        <h3>Veja Alguns Depoimentos Das Nossas Alunas</h3>
        <div className="lista">
          {depoimentos.map((d) => (
            <Image key={d.src} src={d.src} alt="Depoimento de aluna" width={d.w} height={d.h} loading="lazy" sizes="(max-width: 768px) 315px, 210px" />
          ))}
        </div>
      </div>
    </section>
  );
}

import Image from "next/image";

type Foto = { src: string; alt: string; w: number; h: number };

// Desktop: 4 colunas dentro de 1140px. Celular: 1 coluna (bonecas/roupas) ou 2 colunas (amigurumis).
function Grade({ fotos, ami = false }: { fotos: Foto[]; ami?: boolean }) {
  const sizes = ami ? "(max-width: 768px) 50vw, 260px" : "(max-width: 768px) 100vw, 260px";
  return (
    <div className={ami ? "wrap grid4 grid4--ami" : "wrap grid4"}>
      {fotos.map((f) => (
        <Image key={f.src} src={f.src} alt={f.alt} width={f.w} height={f.h} loading="lazy" sizes={sizes} />
      ))}
    </div>
  );
}

const bonecas: Foto[] = [
  { src: "/img/boneca-1.webp", alt: "Boneca de pano", w: 975, h: 1024 },
  { src: "/img/boneca-2.webp", alt: "Boneca de pano", w: 975, h: 1024 },
  { src: "/img/boneca-3.webp", alt: "Boneca de pano", w: 975, h: 1024 },
  { src: "/img/boneca-4.webp", alt: "Boneca de pano", w: 975, h: 1024 },
];
const roupas: Foto[] = [
  { src: "/img/roupa-1.webp", alt: "Roupinha do Oto", w: 800, h: 800 },
  { src: "/img/roupa-2.webp", alt: "Roupinha da Eva", w: 800, h: 800 },
  { src: "/img/roupa-3.webp", alt: "Roupinha da Charlote", w: 800, h: 800 },
  { src: "/img/roupa-4.webp", alt: "Roupinha da Mariana", w: 800, h: 800 },
];
const amigurumis: Foto[] = [1, 2, 3, 4].map((n) => ({ src: `/img/amigurumi-${n}.webp`, alt: "Amigurumi", w: 819, h: 1024 }));

export default function Galerias() {
  return (
    <>
      <p className="cap cap--a wrap">Acesso vitalício a mais de 70 videoaulas completas e detalhadas.</p>
      <Grade fotos={bonecas} />

      <h4 className="cap cap--b">roupinhas e sapatinhos…</h4>
      <Grade fotos={roupas} />

      <p className="cap cap--c">
        Fazendo sua inscrição no curso Bonecas de pano, você receberá como bônus um mini curso de Amigurumis Exclusivos
      </p>
      <Grade fotos={amigurumis} ami />
    </>
  );
}

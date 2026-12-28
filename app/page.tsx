import TopBar from "@/components/TopBar";
import Hero from "@/components/Hero";
import Galerias from "@/components/Galerias";
import VoceVaiLevar from "@/components/VoceVaiLevar";
import Certificado from "@/components/Certificado";
import Professora from "@/components/Professora";
import Depoimentos from "@/components/Depoimentos";
import Planos from "@/components/Planos";
import Garantia from "@/components/Garantia";
import Faq from "@/components/Faq";
import PopupBasico from "@/components/PopupBasico";

// Página principal (/). Mesma ordem de seções da página original.
export default function Home() {
  return (
    <>
      <TopBar />
      <main>
        <Hero />
        <Galerias />
        <VoceVaiLevar />
        <Certificado />
        <Professora />
        <Depoimentos />
        <Planos />
        <Garantia />
        <Faq />
      </main>
      <footer>Copyright © 2026 – Todos os direitos reservados.</footer>
      <PopupBasico />
    </>
  );
}

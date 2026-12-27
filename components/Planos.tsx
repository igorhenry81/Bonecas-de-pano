import Image from "next/image";
import { CHECKOUT } from "@/lib/checkout";

export default function Planos() {
  return (
    <section className="planos" id="planos">
      <div className="wrap">
        <p className="chama">
          Escolha seu plano e comece <b>HOJE MESMO!</b>
        </p>
        <div className="grid">
          <div className="plano">
            <Image src="/img/plano-basico.webp" alt="Plano Básico: acesso por 1 ano, R$10" width={353} height={1024} loading="lazy" sizes="353px" />
            {/* Abre o popup do Básico (components/PopupBasico.tsx) */}
            <a className="btn-oferta" role="button" id="btnBasico" href="#">
              Sim, eu quero essa oferta
            </a>
            <p className="seguro">🔒 Compra 100% segura · Cartão ou PIX</p>
          </div>
          <div className="plano">
            <Image src="/img/plano-vitalicio.webp" alt="Plano Vitalício: acesso vitalício, R$37" width={353} height={1024} loading="lazy" sizes="353px" />
            <a className="btn-oferta" href={CHECKOUT.vitalicio37}>
              Sim, eu quero essa oferta
            </a>
            <p className="seguro">🔒 Compra 100% segura · Cartão ou PIX</p>
          </div>
        </div>
      </div>
    </section>
  );
}

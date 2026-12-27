"use client";

import { useEffect, useRef, useState } from "react";
import { CHECKOUT } from "@/lib/checkout";

// Popup "ANTES DE CONTINUAR" do plano Básico, com o mesmo temporizador de 5 minutos da página original.
// É o único componente com JavaScript no navegador; o resto da página é renderizado no servidor.

function formatar(t: number) {
  const m = Math.floor(t / 60);
  const s = t % 60;
  return String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0");
}

export default function PopupBasico() {
  const [aberto, setAberto] = useState(false);
  const [texto, setTexto] = useState("05:00");
  const timer = useRef<ReturnType<typeof setInterval> | null>(null);

  function pararTimer() {
    if (timer.current) clearInterval(timer.current);
    timer.current = null;
  }

  function abrir() {
    setAberto(true);
    // Mesma lógica do original: começa em 300 s e mostra 00:00 ao terminar.
    let time = 300;
    pararTimer();
    timer.current = setInterval(() => {
      setTexto(formatar(time));
      time--;
      if (time < 0) {
        pararTimer();
        setTexto("00:00");
      }
    }, 1000);
  }

  function fechar() {
    setAberto(false);
    pararTimer();
  }

  useEffect(() => {
    // Igual ao original: qualquer clique em #btnBasico abre o popup.
    const onClick = (e: MouseEvent) => {
      const el = (e.target as Element | null)?.closest?.("#btnBasico");
      if (el) {
        e.preventDefault();
        abrir();
      }
    };
    document.addEventListener("click", onClick);
    return () => {
      document.removeEventListener("click", onClick);
      pararTimer();
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return (
    <div
      id="upOverlay"
      className="up-overlay"
      style={{ display: aberto ? "flex" : "none" }}
      onClick={(e) => {
        if (e.target === e.currentTarget) fechar();
      }}
    >
      <div className="up-box">
        <button className="up-close" type="button" onClick={fechar}>
          ×
        </button>
        <div className="up-title">ANTES DE CONTINUAR</div>
        <div className="timer-box">
          ⚠️ Essa condição especial expira em:
          <div id="countdown" className="timer">
            {texto}
          </div>
        </div>
        <div className="up-sub">O Plano Básico NÃO inclui:</div>
        <ul className="up-list">
          {["100 Moldes", "Certificado de Conclusão", "Grupo VIP", "Novas Atualizações", "Materiais Extras"].map((i) => (
            <li key={i}>
              <span className="x">❌</span>
              {i}
            </li>
          ))}
        </ul>
        <a className="btn-basic" id="goBasic" href={CHECKOUT.basico10} style={{ display: "block", textDecoration: "none" }}>
          CONTINUAR NO BÁSICO (R$10)
        </a>
        <div className="divider">ou</div>
        <div className="benefit">Tenha tudo incluso + acesso vitalício</div>
        <a className="btn-premium" id="goPremium" href={CHECKOUT.completo27} style={{ display: "block", textDecoration: "none" }}>
          QUERO O COMPLETO (R$27)
        </a>
        <div className="price">
          De <span className="old">R$37</span> por apenas <span className="new">R$27</span>
        </div>
      </div>
    </div>
  );
}

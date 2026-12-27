document.querySelectorAll("[data-copy]").forEach((button) => {
  button.addEventListener("click", async () => {
    const text = document.getElementById(button.dataset.copy).textContent;
    try {
      await navigator.clipboard.writeText(text);
      button.textContent = "복사했습니다";
    } catch {
      button.textContent = "복사가 안 됩니다. 위 글을 길게 눌러 주세요";
    }
  });
});

const form = document.getElementById("check");
if (form) {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const box = document.getElementById("verdict");
    const amount = Number(document.getElementById("amount").value.replace(",", ".").trim());
    box.replaceChildren();
    const line = (text) => {
      const p = document.createElement("p");
      p.textContent = text;
      box.append(p);
    };
    if (!(amount > 0)) return line("숫자를 만 원 단위로 적어 주세요. 7만 원이면 7입니다.");
    for (const item of document.querySelectorAll(".quotes li")) {
      const low = Number(item.dataset.low);
      const high = item.dataset.high ? Number(item.dataset.high) : null;
      const what = item.dataset.what;
      if (high === null) line(amount < low ? `${what}: AI가 말한 시작값 ${low}만 원보다 낮습니다. 추가금이 있는지 물어보세요.` : `${what}: AI가 말한 시작값 ${low}만 원 이상입니다.`);
      else if (amount > high) line(`${what}: AI가 말한 ${high}만 원보다 높습니다. 무엇 때문인지 작업 전에 물어보세요.`);
      else if (amount < low) line(`${what}: AI가 말한 ${low}만 원보다 낮습니다. 나중에 붙는 돈이 있는지 물어보세요.`);
      else line(`${what}: AI가 말한 범위 안입니다.`);
    }
  });
}

// Purpose: replay pre-rendered NumPy frames with live command counters.
// Scope: saved data only; model text is displayed with textContent and never executed.
"use strict";
const data = window.PIXEL_MISER;
const byId = (id) => document.getElementById(id);
const selector = byId("icon"),
  modelSelector = byId("model"),
  slider = byId("stroke");
let current,
  frames,
  step = 0,
  timer,
  generation = 0;
const number = (value) =>
  value === null ? "unknown" : value.toLocaleString("en-US");
function stop() {
  clearInterval(timer);
  timer = null;
  byId("play").textContent = step >= Number(slider.max) ? "Replay" : "Play";
}
function paint(id, frame) {
  const canvas = byId(id);
  canvas.getContext("2d").drawImage(frame, 0, 0);
}
function show() {
  slider.value = step;
  for (const key of ["base", "trained"]) {
    const sample = current[key],
      index = Math.min(step, frames[key].length - 1);
    paint(key, frames[key][index]);
    byId(key + "-counter").textContent =
      sample.commands === null
        ? "No parseable program"
        : `${index} / ${sample.commands} commands`;
  }
  byId("position").textContent = `${step}/${slider.max}`;
  if (step >= Number(slider.max)) stop();
}
function play() {
  if (Number(slider.max) === 0) return;
  if (timer) {
    stop();
    return;
  }
  if (step >= Number(slider.max)) step = 0;
  byId("play").textContent = "Pause";
  show();
  timer = setInterval(() => {
    step += 1;
    show();
  }, 350);
}
const loadImage = (url) =>
  new Promise((resolve, reject) => {
    const image = new Image();
    image.onload = () => resolve(image);
    image.onerror = reject;
    image.src = url;
  });
async function choose() {
  stop();
  const version = ++generation;
  byId("play").disabled = true;
  const icon = data.icons[Number(selector.value)],
    name = modelSelector.value;
  const nextCurrent = { base: icon.base, trained: icon.models[name] };
  const nextFrames = Object.fromEntries(
    await Promise.all(
      ["base", "trained"].map(async (key) => [
        key,
        await Promise.all(nextCurrent[key].frames.map(loadImage)),
      ]),
    ),
  );
  const target = await loadImage(icon.target);
  if (version !== generation) return;
  current = nextCurrent;
  frames = nextFrames;
  paint("target", target);
  byId("target-subtitle").textContent =
    `${icon.family} · ${icon.stratum.replaceAll("_", " / ")}`;
  byId("target-counter").textContent =
    `${icon.reference_commands} reference commands`;
  byId("trained-title").textContent = data.models[name];
  byId("trained-subtitle").textContent =
    name === "sft"
      ? "Block-only reference SFT"
      : data.models[name] === "GRPO"
        ? "Image GRPO · fidelity-gated reward"
        : "Reward-selected programs · RS-SFT";
  for (const key of ["base", "trained"]) {
    const sample = current[key];
    byId(key + "-metrics").textContent =
      `F = ${sample.F.toFixed(4)} · ${number(sample.output_tokens)} output tokens · ${sample.finished ? "finished" : sample.truncated ? "truncated" : "failed"}`;
    byId(key + "-code").textContent =
      sample.program || "No parseable program was returned.";
  }
  slider.max = Math.max(frames.base.length, frames.trained.length) - 1;
  step = matchMedia("(prefers-reduced-motion: reduce)").matches
    ? Number(slider.max)
    : 0;
  show();
  byId("play").disabled = false;
  document.body.dataset.icon = icon.id;
  document.body.dataset.model = name;
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) play();
}
if (!data || !data.icons.length) {
  byId("note").textContent =
    "Saved demo data is not available. Generate it with the command in README.md.";
  byId("play").disabled = true;
} else {
  data.icons.forEach((icon, index) => {
    const option = document.createElement("option");
    option.value = index;
    option.textContent = `${icon.family} · ${icon.stratum.replaceAll("_", " / ")} · ${icon.id}`;
    selector.append(option);
  });
  Object.entries(data.models).forEach(([name, label]) => {
    const option = document.createElement("option");
    option.value = name;
    option.textContent = label;
    modelSelector.append(option);
  });
  modelSelector.value = Object.keys(data.models).at(-1);
  selector.addEventListener("change", choose);
  modelSelector.addEventListener("change", choose);
  slider.addEventListener("input", () => {
    stop();
    step = Number(slider.value);
    show();
  });
  byId("play").addEventListener("click", play);
  byId("restart").addEventListener("click", () => {
    stop();
    step = 0;
    show();
  });
  byId("note").textContent =
    "Pilot · every locked icon is selectable. Output tokens include reasoning and the program. Unparseable programs stay blank and retain their failure scores. Playback shows drawing commands, not thinking time. All frames use the Python scorer’s rasterizer.";
  choose().catch(() => {
    stop();
    byId("note").textContent =
      "Saved frames could not load. Regenerate the demo with the README command.";
  });
}

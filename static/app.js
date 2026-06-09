const $ = (id) => document.getElementById(id);

async function loadConfig() {
  const res = await fetch("/api/config");
  const cfg = await res.json();
  cfg.subjects.forEach((s) => {
    const o = document.createElement("option");
    o.value = s.key; o.textContent = s.label;
    $("subject").appendChild(o);
  });
  cfg.models.forEach((m) => {
    const o = document.createElement("option");
    o.value = m.key; o.textContent = m.label;
    $("model").appendChild(o);
  });
  if (!cfg.ready) {
    $("submit").disabled = true;
    $("submit").textContent = "服务未配置 API Key";
  }
}

async function grade() {
  const text = $("text").value.trim();
  const file = $("file").files[0];
  if (!text && !file) {
    alert("请输入或上传作业内容");
    return;
  }
  const fd = new FormData();
  fd.append("subject", $("subject").value);
  fd.append("model", $("model").value);
  fd.append("text", text);
  if (file) fd.append("file", file);

  $("submit").disabled = true;
  $("resultPanel").hidden = false;
  $("resultMeta").textContent = "";
  $("result").innerHTML = '<span class="spinner">批改中，请稍候…</span>';

  try {
    const res = await fetch("/api/grade", { method: "POST", body: fd });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || "批改失败");
    $("resultMeta").textContent = `学科：${data.subject} ｜ 模型：${data.model}`;
    $("result").innerHTML = marked.parse(data.result);
  } catch (e) {
    $("result").innerHTML = `<p style="color:#dc2626">出错了：${e.message}</p>`;
  } finally {
    $("submit").disabled = false;
  }
}

$("submit").addEventListener("click", grade);
loadConfig();

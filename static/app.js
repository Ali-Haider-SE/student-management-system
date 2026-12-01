const API = "/students";
const $ = (id) => document.getElementById(id);

function show(text, ok) { $("msg").textContent = text; $("msg").className = ok ? "ok" : "err"; }

async function load() {
  const res = await fetch(API);
  const data = await res.json();
  $("rows").innerHTML = "";
  $("empty").hidden = data.length > 0;
  data.forEach((s) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `<td>${s.id}</td><td></td><td>${s.mark}</td><td>${s.grade}</td>
      <td><button class="edit">Edit</button> <button class="del">Delete</button></td>`;
    tr.children[1].textContent = s.name;
    tr.querySelector(".edit").onclick = () => startEdit(s);
    tr.querySelector(".del").onclick = () => remove(s.id);
    $("rows").appendChild(tr);
  });
}

function startEdit(s) {
  $("sid").value = s.id; $("name").value = s.name; $("mark").value = s.mark;
  $("form-title").textContent = "Edit Student #" + s.id;
  $("save-btn").textContent = "Update Student"; $("cancel-btn").hidden = false;
}
function resetForm() {
  $("student-form").reset(); $("sid").value = "";
  $("form-title").textContent = "Add Student"; $("save-btn").textContent = "Add Student"; $("cancel-btn").hidden = true;
}
async function remove(id) {
  const res = await fetch(`${API}/${id}`, { method: "DELETE" });
  const body = await res.json();
  show(res.ok ? "Student deleted." : body.error, res.ok); load();
}
$("cancel-btn").onclick = resetForm;
$("student-form").onsubmit = async (e) => {
  e.preventDefault();
  const id = $("sid").value;
  const payload = { name: $("name").value, mark: Number($("mark").value) };
  const res = await fetch(id ? `${API}/${id}` : API, {
    method: id ? "PUT" : "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) });
  const body = await res.json();
  if (res.ok) { show(id ? "Student updated." : "Student added.", true); resetForm(); } else { show(body.error, false); }
  load();
};
load();

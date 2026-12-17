// Theme-Umschalter: speichert die Auswahl im Browser (localStorage).
// Gültige Themes sind alle <option>-Werte des Dropdowns in _layouts/default.html.
(function () {
  var select = document.getElementById("theme-select");
  if (!select) return;
  var valid = Array.prototype.map.call(select.options, function (o) { return o.value; });
  var current = document.documentElement.getAttribute("data-theme") || "default";
  if (valid.indexOf(current) === -1) {
    current = "default";
    document.documentElement.removeAttribute("data-theme");
  }
  select.value = current;
  select.closest(".theme-switch").hidden = false;

  select.addEventListener("change", function () {
    var value = valid.indexOf(select.value) > -1 ? select.value : "default";
    if (value === "default") document.documentElement.removeAttribute("data-theme");
    else document.documentElement.setAttribute("data-theme", value);
    try { localStorage.setItem("theme", value); } catch (e) {}
  });
})();

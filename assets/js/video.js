// Lädt Vimeo/YouTube erst nach Klick auf "Video laden".
document.querySelectorAll(".video[data-src]").forEach(function (box) {
  var button = box.querySelector(".video-load");
  if (!button) return;
  button.addEventListener("click", function () {
    var iframe = document.createElement("iframe");
    iframe.src = box.dataset.src;
    iframe.title = box.dataset.title || "Video";
    iframe.allow = "autoplay; fullscreen; picture-in-picture";
    iframe.allowFullscreen = true;
    box.replaceChildren(iframe);
    iframe.focus();
  });
});

// Sekcja „Polecam”: wczytuje listę tekstów z polecam.json i wstawia ją na stronę.
// Listę aktualizuje skrypt narzedzia/polecam.py (na podstawie arkusza).
(function () {
  var lista = document.getElementById("polecam-lista");
  if (!lista) return;
  var jezyk = document.documentElement.lang;           // "pl", "en" albo "de"
  var adres = lista.dataset.plik;                       // ścieżka do polecam.json

  fetch(adres)
    .then(function (odp) { return odp.json(); })
    .then(function (teksty) {
      teksty.forEach(function (t) {
        var li = document.createElement("li");

        var tytul = document.createElement("span");
        tytul.className = "name";
        tytul.textContent = t.tytul;

        var zrodlo = document.createElement("span");
        zrodlo.className = "where";
        zrodlo.textContent = t.zrodlo;

        var notatka = document.createElement("span");
        notatka.className = "note";
        // notatka w języku strony, a jeśli jej nie ma, to po polsku
        notatka.textContent = t.notatka[jezyk] || t.notatka.pl;

        li.append(tytul, zrodlo, notatka);
        lista.appendChild(li);
      });
    })
    .catch(function () {
      lista.closest("section").hidden = true;            // gdy coś nie zadziała, ukryj sekcję
    });
})();

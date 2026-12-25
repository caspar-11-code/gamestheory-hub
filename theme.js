/*!
Required Notice: Copyright 2026 Kacper (KWH), https://gamestheory.org/
License: PolyForm Noncommercial 1.0.0, https://github.com/caspar-11-code/gamestheory-hub/blob/main/LICENSE
*/
/* gamestheory.org: the chosen theme, set before the first paint. Dark unless the visitor picked light.
   The key is shared with the Męczydupek (AssPainer) page and its panel demo. */
(function (root) {
  "use strict";
  try {
    if (localStorage.getItem("gt-theme") !== "light") return;
    root.dataset.theme = "light";
    document.querySelector('meta[name="theme-color"]').content = "#f3f6fb";
  } catch (e) { /* storage blocked: dark */ }
})(document.documentElement);

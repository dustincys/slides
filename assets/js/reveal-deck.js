/* Shared bootstrapping for the three Reveal 4.5.0 presentations. */
(function () {
  'use strict';
  Reveal.initialize({
    hash: true,
    plugins: [RevealMarkdown, RevealHighlight, RevealNotes]
  });
})();

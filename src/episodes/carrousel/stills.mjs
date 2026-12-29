// Un seul navigateur pour toutes les slides (beaucoup plus rapide que la CLI) : node stills.mjs <bundle> <sortie> id=fichier.png ...
import {openBrowser, getCompositions, renderStill} from '@remotion/renderer';
const [serveUrl, out, ...jobs] = process.argv.slice(2);
const b = await openBrowser('chrome');
const comps = await getCompositions(serveUrl, {puppeteerInstance: b});
await Promise.all([0, 1, 2].map(async (w) => {
  for (const j of jobs.filter((_, i) => i % 3 === w)) {
    const [id, f] = j.split('=');
    const composition = comps.find((c) => c.id === id);
    await renderStill({composition, serveUrl, output: `${out}/${f}`, inputProps: composition.props, puppeteerInstance: b, imageFormat: 'png', overwrite: true});
    console.log(f);
  }
}));
await b.close({silent: true});

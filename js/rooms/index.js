// The rooms, in order. Each one is loaded only when someone opens it.
export const ROOMS = [
  { id: 'hut', key: 'toot-and-trouble-1', name: 'The Witch’s Hut', open: () => import('./hut.js') },
  { id: 'loo', name: 'The Loo of Doom', open: () => import('./loo.js') },
  { id: 'crypt', name: 'Rest in Peas', open: () => import('./crypt.js') },
  { id: 'green', name: 'The Greenhouse Effect', open: () => import('./green.js') },
  { id: 'diner', name: 'Beans & Screams', open: () => import('./diner.js') },
  { id: 'loft', name: 'The Night Before Stinkmas', open: () => import('./loft.js') },
];

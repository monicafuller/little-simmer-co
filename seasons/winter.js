// Current season for the live site.
// To start a season, run: ./start-season.sh winter
// Other ready seasons: fall, spring, summer.
window.SEASON = {
  id: "winter",
  name: "Winter",
  announce: "Winter preorders open soon. Join the list for first access.",
  metaDescription: "Hand-layered simmer pot mixes in clear-front pouches. Winter preorders open soon. Join the list.",
  productLine: "Small-batch simmer pot mixes of dried fruit, whole spices, and herbs, hand-layered in a clear-front pouch. Empty the pouch into water, simmer gently, and let the scent settle through the room.",
  collectionKicker: "Winter collection",
  heroLead: "Warmth, layered ",
  heroEm: "by hand.",
  heroNote: "Packaged to give. Two winter scents, made in small batches.",
  scentsHeading: "Two winter scents",
  scentsLede: "Each pouch is layered by hand; you can see the fruit and spices through the front. Preorders are not open yet. Join the list and we will write when they are.",
  signupHeading: "Winter preorders open soon",
  orderAnswer: "Winter preorders open soon. Join the list below and you will hear before they open to everyone, with pickup and shipping details.",
  colors: {
    accent: "#7A3040",
    accentDeep: "#642632",
    accentSoft: "#E2B7AE",
    secondary: "#A15A2A",
    tertiary: "#5F6B52",
    wash: "#F7EBE4",
    preorder: "#3A2428",
    perk: "#C98478"
  },
  scents: [
    {
      id: "cranberry",
      mc: "group[23951][1]",
      name: "Cranberry Orange",
      desc: "Bright, tart, and quietly wintry. Sweet orange slices and cranberries over warm cinnamon and clove.",
      notes: ["Orange zest", "Cranberry", "Cinnamon, clove"],
      items: ["Orange slices", "Cranberries", "Cinnamon sticks", "Whole cloves"],
      color: "#7A3040",
      wash: "#F6E8E3",
      line: "#E4C9C2",
      chip: "#E0C2BA"
    },
    {
      id: "cider",
      mc: "group[23951][2]",
      name: "Spiced Cider",
      desc: "Like a warm mug by the fire. Apple slices and orange with cinnamon, clove, and star anise.",
      notes: ["Apple", "Orange", "Cinnamon, clove"],
      items: ["Apple slices", "Orange slices", "Cinnamon sticks", "Cloves", "Star anise"],
      color: "#A15A2A",
      wash: "#F7EBD8",
      line: "#E6D3B4",
      chip: "#E2CBA8"
    }
  ]
};

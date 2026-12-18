// Current season for the live site.
// To start a season, run: ./start-season.sh christmas
// Other ready seasons: fall, spring, summer.
window.SEASON = {
  id: "christmas",
  name: "Christmas",
  announce: "Christmas preorders open soon. Join the list for first access.",
  collectionKicker: "Christmas collection",
  heroLead: "Warmth, layered ",
  heroEm: "by hand.",
  heroNote: "Packaged to give. Two Christmas scents, made in small batches.",
  scentsHeading: "Two Christmas scents",
  scentsLede: "Each jar is layered by hand and labeled with its ingredients. Preorders are not open yet. Join the list and we will write when they are.",
  signupHeading: "Christmas preorders open soon",
  orderAnswer: "Christmas preorders open soon. Join the list below and you will hear before they open to everyone, with pickup and shipping details.",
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
      desc: "Bright, tart, and quietly festive. Sweet orange slices and cranberries over warm cinnamon and clove.",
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

// Everything client-specific lives here: swap the brand, products and colours, keep the engine.
// NAFAS is a fictional demo brand. Never ship a real client's claims here without the brand bible.
export const brand = {
  name: "NAFAS",
  nameAr: "نَفَس",
  product: "Cold Brew",
  productAr: "قهوة باردة",
  size: "250 ML",
  cta: "اطلبها الحين",
  ctaHref: "#order",
};

// One entry per product. `bg` is the background gradient (dark, light, accent); `label` paints the can.
export const flavors = [
  {
    id: "original",
    name: "Original",
    nameAr: "أصلي",
    line: "البداية الصح لكل صبح",
    note: "Slow-steeped coffee, nothing else.",
    label: { base: "#2b1a12", ink: "#f3e6d4", accent: "#c8894f" },
    bg: ["#120a06", "#3a2418", "#c8894f"],
  },
  {
    id: "cardamom",
    name: "Cardamom",
    nameAr: "هيل",
    line: "ريحة المجلس بعلبة",
    note: "Cold brew with green cardamom.",
    label: { base: "#1f3b2c", ink: "#eef3e2", accent: "#9fc77a" },
    bg: ["#08140e", "#1f3b2c", "#9fc77a"],
  },
  {
    id: "saffron",
    name: "Saffron",
    nameAr: "زعفران",
    line: "ذهب الضيافة",
    note: "Cold brew with a thread of saffron.",
    label: { base: "#b5521b", ink: "#fff1dc", accent: "#ffc15e" },
    bg: ["#1a0b03", "#7a3410", "#ffc15e"],
  },
  {
    id: "date",
    name: "Date",
    nameAr: "تمر",
    line: "حلاوة النخلة",
    note: "Cold brew with date syrup.",
    label: { base: "#4a1420", ink: "#fbe3e0", accent: "#e0866b" },
    bg: ["#12040a", "#4a1420", "#e0866b"],
  },
];

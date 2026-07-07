import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      fontFamily: {
        arabic: ["var(--font-ibm-plex-arabic)", "Tahoma", "sans-serif"],
      },
      colors: {
        ink: "#12181A",        // near-black charcoal, primary surface
        ink2: "#1B2426",       // secondary surface (cards, sidebar)
        parchment: "#EFE9DC",  // warm off-white for text on dark
        brass: "#B08D4F",      // signature accent — used sparingly
        emerald: "#1B6E52",    // secondary accent for actions/success
        wine: "#5C1F2E",       // rare accent for alerts/emphasis
      },
      backgroundImage: {
        "star-weave": "url('/pattern-star.svg')",
      },
    },
  },
  plugins: [],
};

export default config;

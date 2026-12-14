/**
 * SETU design tokens — derived from the sibling web artifact's index.css.
 * Warm paper palette with marigold accent.
 */
const colors = {
  light: {
    text: '#1A1208',
    tint: '#E8940A',

    background: '#F8F3E8',
    foreground: '#1A1208',

    card: '#FFFDF6',
    cardForeground: '#1A1208',

    primary: '#E8940A',
    primaryForeground: '#FFFDF6',

    secondary: '#EDE8DA',
    secondaryForeground: '#1A1208',

    muted: '#EDE8DA',
    mutedForeground: '#7A6A4F',

    accent: '#E8940A',
    accentForeground: '#FFFDF6',

    destructive: '#E5361A',
    destructiveForeground: '#FFFDF6',

    border: '#D9D3C4',
    input: '#D9D3C4',
  },

  // Match the web app's --radius: 2px — very minimal for organic paper feel
  radius: 2,
};

export default colors;

export default {
  content: ['./index.html', './src/**/*.{vue,js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        ink: '#1A1110',
        sand: '#2B1D1B',
        accent: '#C47A5A',
        moss: '#8F756B',
        bone: '#F3E7DF',
        ember: '#241715',
        haze: '#C8B2A7'
      },
      fontFamily: {
        display: ['"Segoe UI"', '"Trebuchet MS"', 'sans-serif'],
        body: ['"Trebuchet MS"', '"Segoe UI"', 'sans-serif']
      },
      boxShadow: {
        soft: '0 24px 60px rgba(8, 5, 5, 0.38)'
      }
    }
  },
  plugins: []
}

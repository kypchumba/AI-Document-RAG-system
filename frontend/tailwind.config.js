export default {
  content: ['./index.html', './src/**/*.{vue,js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        ink: '#152238',
        sand: '#f6f1e7',
        accent: '#d66a3d',
        moss: '#6c7a4f'
      },
      fontFamily: {
        display: ['Georgia', 'serif'],
        body: ['"Trebuchet MS"', 'sans-serif']
      },
      boxShadow: {
        soft: '0 24px 60px rgba(21, 34, 56, 0.12)'
      }
    }
  },
  plugins: []
}

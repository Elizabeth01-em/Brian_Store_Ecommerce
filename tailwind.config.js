/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './store/templates/**/*.html', // Scan all HTML files in our app's templates
    './templates/**/*.html' // Also scan a root templates folder if you have one
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
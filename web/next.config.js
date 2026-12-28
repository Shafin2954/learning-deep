// Old chapter addresses, written by tools/renumber_course.py. Temporary, because chapters may move again.
const redirects = Object.entries(require('./redirects.json')).map(([source, destination]) => ({
  source,
  destination,
  permanent: false,
}));

/** @type {import('next').NextConfig} */
const nextConfig = {
  // Configure pageExtensions to include md and mdx
  pageExtensions: ['ts', 'tsx', 'js', 'jsx', 'md', 'mdx'],

  redirects: async () => redirects,

  // Optional: Add MDX support via @next/mdx
  // We'll handle MDX in a custom way for more control

  // Images configuration for future use
  images: {
    domains: [],
  },

  // Experimental features if needed
  experimental: {
    // appDir: true, // Already default in Next.js 13+
  },
};

module.exports = nextConfig;
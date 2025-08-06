
const features = [
  {
    title: 'Prompt Designer',
    desc: 'Craft & refine AI prompts for any business case.',
    icon: '📝',
  },
  {
    title: 'Workflow Builder',
    desc: 'Automate end-to-end processes by integrating AI with your favorite tools.',
    icon: '🔗',
  },
  {
    title: 'Team Training',
    desc: 'Onboard your staff with prompt-engineering best practices.',
    icon: '🎓',
  },
  {
    title: 'Performance Analytics',
    desc: 'Monitor & improve AI output with real-time metrics.',
    icon: '📊',
  },
];

const testimonials = [
  {
    quote: 'Prompt-eng streamlined our AI workflows and improved our team’s productivity.',
    name: 'Alex Kim',
    title: 'AI Consultant',
    rating: 4,
    img: 'https://randomuser.me/api/portraits/men/32.jpg',
  },
  {
    quote: 'The analytics and training modules are game changers for our operations.',
    name: 'Sara Lee',
    title: 'Operations Manager',
    rating: 4,
    img: 'https://randomuser.me/api/portraits/women/44.jpg',
  },
  {
    quote: 'Easy to use, powerful, and the support is fantastic!',
    name: 'Devon Patel',
    title: 'Dev Lead',
    rating: 4,
    img: 'https://randomuser.me/api/portraits/men/65.jpg',
  },
];

import Link from 'next/link';

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-900 via-purple-800 to-blue-400 text-white flex flex-col items-center">
      {/* Hero Section */}
      <header className="py-20 px-8 w-full max-w-7xl mx-auto text-center bg-opacity-80 backdrop-blur-md rounded-b-3xl shadow-xl">
        <h1 className="text-5xl font-extrabold mb-4 drop-shadow-lg">Transform AI Prompt Engineering & Automation Into Your Competitive Edge</h1>
        <p className="text-xl mb-8 max-w-2xl mx-auto">Design & optimize tailored AI prompts, build seamless AI-powered workflows, train your team, and track performance metrics—all in one platform.</p>
        <div className="flex justify-center gap-6 mb-12">
          <Link href="/signup" className="px-8 py-3 bg-gradient-to-r from-blue-500 to-purple-500 rounded-full font-bold shadow-lg hover:scale-105 transition">Get Started</Link>
          <Link href="/demo" className="px-8 py-3 bg-white bg-opacity-10 border border-white rounded-full font-bold hover:bg-opacity-20 transition">Request a Demo</Link>
        </div>
        <div className="flex justify-center">
          <img src="/ai-brain-3d.svg" alt="AI Brain Illustration" className="w-80 h-80 object-contain mx-auto drop-shadow-2xl" />
        </div>
      </header>

      {/* Features Grid */}
      <section className="py-20 px-8 w-full max-w-7xl mx-auto">
        <h2 className="text-3xl font-bold mb-8 text-center">Key Features</h2>
        <div className="grid grid-cols-4 gap-10">
          {features.map((f, i) => (
            <div key={i} className="bg-white bg-opacity-10 rounded-2xl p-8 flex flex-col items-center shadow-lg hover:shadow-2xl transition hover:-translate-y-1 border border-white/10 min-h-[260px]">
              <div className="text-5xl mb-4">{f.icon}</div>
              <h3 className="text-xl font-semibold mb-2">{f.title}</h3>
              <p className="text-base text-blue-100 text-center">{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* How It Works Timeline */}
      <section className="py-20 px-8 w-full max-w-7xl mx-auto bg-white bg-opacity-5 rounded-2xl shadow-lg">
        <h2 className="text-3xl font-bold mb-8 text-center">How It Works</h2>
        <div className="flex flex-row items-center justify-center gap-16">
          <div className="flex flex-col items-center">
            <div className="w-16 h-16 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full flex items-center justify-center text-3xl font-bold mb-2">1</div>
            <span className="font-semibold">Select your use case</span>
          </div>
          <div className="h-12 w-1 bg-gradient-to-b md:bg-gradient-to-r from-blue-500 to-purple-500 md:h-1 md:w-24 mx-4" />
          <div className="flex flex-col items-center">
            <div className="w-16 h-16 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full flex items-center justify-center text-3xl font-bold mb-2">2</div>
            <span className="font-semibold">Customize prompts & automate workflows</span>
          </div>
          <div className="h-12 w-1 bg-gradient-to-b md:bg-gradient-to-r from-blue-500 to-purple-500 md:h-1 md:w-24 mx-4" />
          <div className="flex flex-col items-center">
            <div className="w-16 h-16 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full flex items-center justify-center text-3xl font-bold mb-2">3</div>
            <span className="font-semibold">Launch, train your team, and measure impact</span>
          </div>
        </div>
      </section>

      {/* Testimonials */}
      <section className="py-20 px-8 w-full max-w-7xl mx-auto">
        <h2 className="text-3xl font-bold mb-8 text-center">What Our Users Say</h2>
        <div className="grid grid-cols-3 gap-10">
          {testimonials.map((t, i) => (
            <div key={i} className="bg-white bg-opacity-10 rounded-2xl p-8 flex flex-col items-center shadow-lg border border-white/10 min-h-[260px]">
              <img src={t.img} alt={t.name} className="w-16 h-16 rounded-full mb-4 border-4 border-blue-400" />
              <p className="italic text-blue-100 mb-4">“{t.quote}”</p>
              <div className="flex items-center mb-2">
                {Array.from({ length: t.rating }).map((_, j) => (
                  <span key={j} className="text-yellow-400 text-xl">★</span>
                ))}
                {Array.from({ length: 5 - t.rating }).map((_, j) => (
                  <span key={j} className="text-gray-400 text-xl">★</span>
                ))}
              </div>
              <div className="text-blue-200 font-semibold">{t.name}</div>
              <div className="text-blue-300 text-sm">{t.title}</div>
            </div>
          ))}
        </div>
      </section>

      {/* Pricing Teaser */}
      <section className="py-16 px-8 w-full max-w-7xl mx-auto text-center bg-white bg-opacity-5 rounded-2xl shadow-lg mt-8">
        <h2 className="text-2xl font-bold mb-2">Plans starting at <span className="text-3xl text-blue-300 font-extrabold">€199/mo</span></h2>
        <Link href="/pricing" className="text-blue-200 underline font-semibold">Compare Plans</Link>
      </section>

      {/* Footer */}
      <footer className="py-10 px-8 w-full max-w-7xl mx-auto flex flex-row items-center justify-between bg-gradient-to-r from-blue-900 to-purple-800 text-blue-100 rounded-t-2xl mt-12 shadow-xl">
        <div className="flex items-center gap-2">
          <img src="/logo.svg" alt="Prompt-eng Logo" className="w-10 h-10" />
          <span className="font-bold text-xl">Prompt-eng</span>
        </div>
        <nav className="flex gap-8">
          <Link href="/features">Features</Link>
          <Link href="/pricing">Pricing</Link>
          <Link href="/docs">Docs</Link>
          <Link href="/blog">Blog</Link>
          <Link href="/contact">Contact</Link>
        </nav>
        <div className="flex gap-6">
          <a href="#" aria-label="Twitter"><svg className="w-7 h-7" fill="currentColor" viewBox="0 0 24 24"><path d="M24 4.557a9.93 9.93 0 0 1-2.828.775 4.932 4.932 0 0 0 2.165-2.724c-.951.564-2.005.974-3.127 1.195A4.92 4.92 0 0 0 16.616 3c-2.73 0-4.942 2.21-4.942 4.932 0 .386.045.762.127 1.124C7.728 8.807 4.1 6.884 1.671 3.965c-.423.722-.666 1.561-.666 2.475 0 1.708.87 3.216 2.188 4.099a4.904 4.904 0 0 1-2.237-.616c-.054 2.281 1.581 4.415 3.949 4.89a4.936 4.936 0 0 1-2.224.084c.627 1.956 2.444 3.377 4.6 3.417A9.867 9.867 0 0 1 0 21.543a13.94 13.94 0 0 0 7.548 2.209c9.057 0 14.009-7.496 14.009-13.986 0-.213-.005-.425-.014-.636A9.936 9.936 0 0 0 24 4.557z"/></svg></a>
          <a href="#" aria-label="LinkedIn"><svg className="w-7 h-7" fill="currentColor" viewBox="0 0 24 24"><path d="M19 0h-14c-2.76 0-5 2.24-5 5v14c0 2.76 2.24 5 5 5h14c2.76 0 5-2.24 5-5v-14c0-2.76-2.24-5-5-5zm-11 19h-3v-9h3v9zm-1.5-10.28c-.966 0-1.75-.79-1.75-1.75s.784-1.75 1.75-1.75 1.75.79 1.75 1.75-.784 1.75-1.75 1.75zm13.5 10.28h-3v-4.5c0-1.08-.02-2.47-1.5-2.47-1.5 0-1.73 1.17-1.73 2.38v4.59h-3v-9h2.89v1.23h.04c.4-.76 1.38-1.56 2.84-1.56 3.04 0 3.6 2 3.6 4.59v4.74z"/></svg></a>
        </div>
        <div className="text-xs">© 2025 Prompt-eng. All rights reserved.</div>
      </footer>
    </div>
  );
}

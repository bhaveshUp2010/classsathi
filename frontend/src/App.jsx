import { useState } from "react";

function Mark() {
  return (
    <span className="brand-mark" aria-hidden="true">
      <span />
      <span />
      <span />
      <span />
    </span>
  );
}

function ArrowIcon() {
  return (
    <svg aria-hidden="true" viewBox="0 0 20 20" fill="none">
      <path d="M4.2 10h11.6M10 4.2l5.8 5.8-5.8 5.8" />
    </svg>
  );
}

const features = [
  {
    number: "01",
    title: "Plan with a little more ease",
    description:
      "Turn a lesson idea into a clear, classroom-ready plan that fits your students.",
    tone: "feature-card--lavender",
  },
  {
    number: "02",
    title: "See the learner behind the score",
    description:
      "Keep each student's progress, strengths, and next steps close at hand.",
    tone: "feature-card--green",
  },
  {
    number: "03",
    title: "Make practice feel personal",
    description:
      "Create focused practice that helps every learner move forward at their own pace.",
    tone: "feature-card--peach",
  },
];

function App() {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);

  return (
    <>
      <div className="announcement">
        <span>Meet your new teaching companion</span>
        <span className="announcement-arrow" aria-hidden="true">
          ›
        </span>
      </div>

      <header className="site-header">
        <a className="brand" href="#" aria-label="ClassSaathi home">
          <Mark />
          <span>ClassSaathi</span>
        </a>
        <nav
          className={`main-nav${mobileMenuOpen ? " main-nav--open" : ""}`}
          id="main-navigation"
          aria-label="Main navigation"
        >
          <a href="#how-it-helps" onClick={() => setMobileMenuOpen(false)}>
            How it helps
          </a>
          <a href="#for-tutors" onClick={() => setMobileMenuOpen(false)}>
            For tutors
          </a>
        </nav>
        <a className="button button--small" href="#for-tutors">
          Meet your Saathi <ArrowIcon />
        </a>
        <button
          className="menu-button"
          type="button"
          aria-label={mobileMenuOpen ? "Close navigation" : "Open navigation"}
          aria-expanded={mobileMenuOpen}
          aria-controls="main-navigation"
          onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
        >
          <span />
          <span />
          <span />
        </button>
      </header>

      <main>
        <section className="hero" id="for-tutors">
          <p className="eyebrow">A LITTLE MORE MAGIC IN EVERY LESSON</p>
          <h1>
            Teach with heart.
            <br />
            <em>We’ll help with the rest.</em>
          </h1>
          <p className="hero-copy">
            Your thoughtful teaching, with a little AI by your side.
            <br className="desktop-break" /> Plan lessons, understand every learner,
            and make progress feel personal.
          </p>
          <a className="button hero-button" href="#how-it-helps">
            Explore ClassSaathi <ArrowIcon />
          </a>
          <p className="availability">Made for tutors. Ready for Hindi, English &amp; Hinglish.</p>
          <div className="hero-decoration" aria-hidden="true">
            <span>good teaching starts with listening · </span>
          </div>
        </section>

        <section className="features-section" id="how-it-helps">
          <div className="section-heading">
            <div>
              <p className="eyebrow">YOUR CLASSROOM, IN FOCUS</p>
              <h2>More time for the <em>“aha!”</em> moments.</h2>
            </div>
            <p className="section-intro">
              The everyday tools you need to bring thoughtful, personal learning
              to every student.
            </p>
          </div>

          <div className="feature-grid">
            {features.map((feature) => (
              <article className={`feature-card ${feature.tone}`} key={feature.number}>
                <span className="feature-number">{feature.number}</span>
                <div className="feature-icon" aria-hidden="true">
                  {feature.number === "01" && "✳"}
                  {feature.number === "02" && "◌"}
                  {feature.number === "03" && "✦"}
                </div>
                <h3>{feature.title}</h3>
                <p>{feature.description}</p>
                <a href="#for-tutors" aria-label={`Learn about ${feature.title}`}>
                  <ArrowIcon />
                </a>
              </article>
            ))}
          </div>
        </section>

        <footer className="site-footer">
          <a className="brand brand--footer" href="#">
            <Mark />
            <span>ClassSaathi</span>
          </a>
          <p>A little more support for the people who make a difference.</p>
          <span className="footer-note">Made for every kind of classroom.</span>
        </footer>
      </main>
    </>
  );
}

export default App;


import { useState } from 'react'
import ProfessionalSkillAssessment from './ProfessionalSkillAssessment'

const careers = [
  {
    name: 'Frontend Developer',
    icon: '🎨',
    subtitle: 'Build beautiful websites and user interfaces.',
    skills: 'HTML · CSS · JavaScript · React',
    color: '#0284c7'
  },
  {
    name: 'Backend Developer',
    icon: '⚙️',
    subtitle: 'Build powerful servers, APIs and databases.',
    skills: 'Python · Java · APIs · Databases',
    color: '#7c3aed'
  },
  {
    name: 'Full Stack Developer',
    icon: '💻',
    subtitle: 'Work on both frontend and backend development.',
    skills: 'HTML · CSS · React · Python',
    color: '#059669'
  },
  {
    name: 'Data Analyst',
    icon: '📊',
    subtitle: 'Turn data into meaningful insights.',
    skills: 'SQL · Excel · Python · Power BI',
    color: '#d97706'
  },
  {
    name: 'AI / ML Engineer',
    icon: '🤖',
    subtitle: 'Build intelligent systems using AI and machine learning.',
    skills: 'Python · Machine Learning · AI',
    color: '#db2777'
  },
  {
    name: 'Software Engineer',
    icon: '🚀',
    subtitle: 'Design, develop and maintain software applications.',
    skills: 'Programming · DSA · Software Design',
    color: '#ea580c'
  }
]

function SkillGapAnalyzer({ accessToken, onNext, onPrevious, onDashboard }) {
  const [showCareers, setShowCareers] = useState(false)
  const [selectedCareer, setSelectedCareer] = useState('')

  if (selectedCareer) {
    return (
      <ProfessionalSkillAssessment
        careerGoal={selectedCareer}
        onBack={() => setSelectedCareer('')}
        onNext={onNext}
      />
    )
  }

  return (
    <div className="career-page">
      <style>{`
        .career-page {
          min-height: 100vh;
          padding: 35px 22px 60px;
          color: #172554;
          background:
            radial-gradient(ellipse at 8% 0%, rgba(96,165,250,.16), transparent 38%),
            radial-gradient(ellipse at 92% 15%, rgba(167,139,250,.13), transparent 35%),
            #f5f8ff;
          font-family: Inter, system-ui, sans-serif;
          box-sizing: border-box;
        }

        .career-page * {
          box-sizing: border-box;
        }

        .career-container {
          max-width: 1120px;
          margin: 0 auto;
        }

        .career-top {
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 15px;
          margin-bottom: 55px;
        }

        .career-brand {
          font-size: 25px;
          font-weight: 850;
          letter-spacing: -.8px;
          color: #172554;
        }

        .career-brand span {
          color: #2563eb;
        }

        .career-tag {
          padding: 9px 15px;
          border: 1px solid #bfdbfe;
          border-radius: 30px;
          background: #eff6ff;
          color: #1d4ed8;
          font-size: 11px;
          font-weight: 800;
          letter-spacing: .5px;
        }

        .career-heading {
          text-align: center;
          max-width: 720px;
          margin: 0 auto 42px;
        }

        .career-eyebrow {
          color: #2563eb;
          font-size: 12px;
          font-weight: 850;
          letter-spacing: 2.5px;
          text-transform: uppercase;
        }

        .career-heading h1 {
          margin: 16px 0;
          color: #172554;
          font-size: clamp(32px, 5vw, 49px);
          font-weight: 850;
          line-height: 1.18;
          letter-spacing: -1.8px;
        }

        .career-heading h1 span {
          color: #2563eb;
        }

        .career-heading p {
          color: #64748b;
          font-size: 16px;
          line-height: 1.8;
          max-width: 620px;
          margin: 0 auto;
        }

        .field-card {
          position: relative;
          overflow: hidden;
          max-width: 810px;
          margin: 0 auto;
          padding: 38px;
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 25px;
          border: 1px solid #dbeafe;
          border-radius: 25px;
          background: linear-gradient(120deg, #ffffff, #f0f6ff);
          box-shadow: 0 15px 45px rgba(37,99,235,.09);
          transition: .25s ease;
        }

        .field-card:hover {
          border-color: #93c5fd;
          transform: translateY(-3px);
          box-shadow: 0 20px 50px rgba(37,99,235,.13);
        }

        .field-icon {
          width: 76px;
          height: 76px;
          display: grid;
          place-items: center;
          border-radius: 20px;
          background: #dbeafe;
          border: 1px solid #bfdbfe;
          font-size: 38px;
          flex-shrink: 0;
        }

        .field-card h2 {
          margin: 0 0 10px;
          color: #172554;
          font-size: 27px;
          font-weight: 800;
        }

        .field-card p {
          margin: 0;
          color: #64748b;
          line-height: 1.75;
          font-size: 14px;
        }

        .field-select {
          flex-shrink: 0;
          padding: 14px 23px;
          border: 0;
          border-radius: 12px;
          color: #ffffff;
          background: linear-gradient(135deg, #2563eb, #4f46e5);
          font-size: 14px;
          font-weight: 800;
          cursor: pointer;
          box-shadow: 0 7px 18px rgba(37,99,235,.2);
          transition: .2s;
        }

        .field-select:hover {
          filter: brightness(1.08);
          transform: translateY(-2px);
          box-shadow: 0 10px 22px rgba(37,99,235,.28);
        }

        .career-section {
          margin-top: 48px;
          animation: careerAppear .4s ease;
        }

        @keyframes careerAppear {
          from { opacity: 0; transform: translateY(12px); }
          to { opacity: 1; transform: translateY(0); }
        }

        .career-section-heading {
          text-align: center;
          margin-bottom: 30px;
        }

        .career-section-heading h2 {
          color: #172554;
          font-size: 28px;
          font-weight: 800;
          margin: 12px 0 9px;
        }

        .career-section-heading p {
          color: #64748b;
          margin: 0;
          line-height: 1.7;
          font-size: 14px;
        }

        .career-grid {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 20px;
        }

        .career-option {
          position: relative;
          min-height: 215px;
          padding: 24px;
          text-align: left;
          color: #172554;
          border: 1px solid #e2e8f0;
          border-radius: 19px;
          background: #ffffff;
          cursor: pointer;
          transition: .25s ease;
          box-shadow: 0 5px 18px rgba(15,23,42,.035);
        }

        .career-option:hover {
          transform: translateY(-5px);
          border-color: var(--career-color);
          background: #ffffff;
          box-shadow: 0 15px 35px rgba(15,23,42,.09);
        }

        .career-option-icon {
          width: 50px;
          height: 50px;
          display: grid;
          place-items: center;
          margin-bottom: 18px;
          border-radius: 15px;
          background: color-mix(in srgb, var(--career-color) 12%, white);
          border: 1px solid color-mix(in srgb, var(--career-color) 18%, white);
          font-size: 25px;
        }

        .career-option h3 {
          color: #172554;
          margin: 0 0 9px;
          font-size: 18px;
          font-weight: 800;
        }

        .career-option p {
          margin: 0 0 15px;
          min-height: 43px;
          color: #64748b;
          font-size: 13px;
          line-height: 1.7;
        }

        .career-skills {
          color: var(--career-color);
          font-size: 11px;
          font-weight: 800;
          line-height: 1.7;
        }

        .career-arrow {
          position: absolute;
          top: 25px;
          right: 22px;
          color: #94a3b8;
          font-size: 20px;
          transition: .2s;
        }

        .career-option:hover .career-arrow {
          color: var(--career-color);
          transform: translate(3px, -3px);
        }

        .career-back {
          display: block;
          margin: 30px auto 0;
          padding: 12px 21px;
          border: 1px solid #cbd5e1;
          border-radius: 11px;
          background: #ffffff;
          color: #334155;
          font-size: 13px;
          font-weight: 750;
          cursor: pointer;
          transition: .2s;
        }

        .career-back:hover {
          background: #eff6ff;
          border-color: #93c5fd;
          color: #1d4ed8;
        }

        .career-footer {
          margin-top: 60px;
          text-align: center;
          color: #94a3b8;
          font-size: 12px;
          font-weight: 600;
        }

        @media (max-width: 850px) {
          .career-grid {
            grid-template-columns: repeat(2, minmax(0, 1fr));
          }
        }

        @media (max-width: 560px) {
          .career-page {
            padding: 23px 15px 45px;
          }

          .career-top {
            margin-bottom: 40px;
            align-items: flex-start;
          }

          .career-brand {
            font-size: 22px;
          }

          .career-tag {
            font-size: 9px;
            padding: 8px 10px;
          }

          .career-heading h1 {
            letter-spacing: -1px;
          }

          .field-card {
            padding: 25px 20px;
            flex-direction: column;
            align-items: flex-start;
          }

          .field-select {
            width: 100%;
          }

          .career-grid {
            grid-template-columns: 1fr;
          }

          .career-option {
            min-height: auto;
          }

          .career-option p {
            min-height: auto;
          }
        }
      `}</style>

      <div className="career-container">
        <header className="career-top">
          <div className="career-brand">
            Career<span>Proof</span>
          </div>

          <div className="career-tag">
            YOUR CAREER JOURNEY STARTS HERE
          </div>
        </header>

        <section className="career-heading">
          <div className="career-eyebrow">
            Discover Your Potential
          </div>

          <h1>
            Build Your Future.<br />
            <span>Choose Your Career.</span>
          </h1>

          <p>
            Explore your interests, identify your skills and take
            the next step towards a successful professional career.
          </p>
        </section>

        <section className="field-card">
          <div className="field-icon">💻</div>

          <div style={{ flex: 1 }}>
            <h2>IT & Technology</h2>
            <p>
              Explore software development, data, artificial intelligence
              and other exciting technology career paths.
            </p>
          </div>

          <button
            className="field-select"
            onClick={() => setShowCareers(true)}
          >
            Explore IT Careers →
          </button>
        </section>

        {showCareers && (
          <section className="career-section">
            <div className="career-section-heading">
              <div className="career-eyebrow">
                IT & Technology
              </div>

              <h2>Choose Your Career Path</h2>

              <p>
                Select the career you want to pursue.
                Your personalized skill assessment will begin next.
              </p>
            </div>

            <div className="career-grid">
              {careers.map(career => (
                <button
                  key={career.name}
                  className="career-option"
                  style={{ '--career-color': career.color }}
                  onClick={() => setSelectedCareer(career.name)}
                >
                  <span className="career-arrow">↗</span>

                  <div className="career-option-icon">
                    {career.icon}
                  </div>

                  <h3>{career.name}</h3>

                  <p>{career.subtitle}</p>

                  <div className="career-skills">
                    {career.skills}
                  </div>
                </button>
              ))}
            </div>

            <button
              className="career-back"
              onClick={() => setShowCareers(false)}
            >
              ← Back to Field Selection
            </button>
          </section>
        )}

        <footer className="career-footer">
          CareerProof · Discover Skills. Build Careers. Prove Your Potential.
        </footer>
      </div>
    </div>
  )
}

export default SkillGapAnalyzer

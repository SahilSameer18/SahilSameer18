from pathlib import Path
R=Path(__file__).resolve().parents[1]
def picture(stem,alt,adaptive=True,width='100%'):
 prefix='assets/profile/'
 rows=['<picture>']
 if adaptive:
  rows += [f'  <source media="(max-width: 700px) and (prefers-color-scheme: dark)" srcset="{prefix}{stem}-mobile-dark.svg">',
  f'  <source media="(max-width: 700px) and (prefers-color-scheme: light)" srcset="{prefix}{stem}-mobile-light.svg">']
 tag='-desktop' if adaptive else ''
 rows += [f'  <source media="(prefers-color-scheme: dark)" srcset="{prefix}{stem}{tag}-dark.svg">',
 f'  <source media="(prefers-color-scheme: light)" srcset="{prefix}{stem}{tag}-light.svg">',
 f'  <img src="{prefix}{stem}{tag}-dark.svg" alt="{alt}" width="{width}">',
 '</picture>']
 return '\n'.join(rows)
def linked_image(stem,alt,url,width,adaptive=False):
 return f'<a href="{url}">\n{picture(stem,alt,adaptive,width)}\n</a>'
out=picture('hero','Sahil Sameer Siddique — Software engineer. Backend-focused full stack. APIs, data, and AI that behave.')
out+='\n\n<div align="center">\n\n'
for stem,label,url in [
 ('portfolio','Visit my portfolio','https://sahil-sameer-portfolio.vercel.app/'),
 ('linkedin','Connect on LinkedIn','https://www.linkedin.com/in/sahil-sameer-siddique/'),
 ('contact','Email Sahil','mailto:sahilsameer.dev18@gmail.com')]:
 out+=linked_image('link-'+stem,label,url,120)+'\n'
out+='\n**Delhi, India · Open to backend and full-stack opportunities**\n\n</div>\n\n'
out+='## Engineering evidence\n\n'
for stem,alt,url in [
 ('throughput','PrepStack: 5.1 times local throughput improvement, 24 to 122 requests per second. Open the scaling report.','https://github.com/SahilSameer18/prepstack/blob/194d5a7deb26704efc743d95df4c089202bbaa8d/docs/research/SCALING_REPORT.md'),
 ('sync','InForge: approximately 16-second Gmail sync in a recorded live test, October 2026. Open the test context.','https://github.com/SahilSameer18/InForge/blob/6ae2e27ef6ad14a8cc4edc70d9a2093a3ad7eddb/README.md#measured-performance-live-deployment-not-design-targets'),
 ('tests','PrepStack: 1,214 server tests reported passing locally on 19 December 2026. Open the test report.','https://github.com/SahilSameer18/prepstack/blob/194d5a7deb26704efc743d95df4c089202bbaa8d/TESTING.md')]:
 out+=linked_image('evidence-'+stem,alt,url,250)+'\n'
out+='\n<sub>Historical, documented results: PrepStack throughput was measured at 100 concurrent requests on a laptop with an in-memory database; InForge sync was a recorded live test. These are not production capacity or latency guarantees. Test totals refer to the dated local report.</sub>\n\n'
out+='''## Building the systems behind the interface

I’m **Sahil Sameer Siddique**, a full-stack developer with a backend focus. I build secure APIs, reliable data flows, background jobs and AI features with explicit guardrails, then connect them to useful React interfaces.

I care about the engineering at the edges: validation, access control, idempotency, recovery and clear failure states.

## Selected engineering work

'''
projects=[
 ('inforge','InForge','https://github.com/SahilSameer18/InForge','https://inforge-s.vercel.app/',
  '**AI proposes. Rules govern execution.** InForge is a Gmail triage platform where deterministic safety policies allow, block or request approval for suggested actions. Pub/Sub notifications feed BullMQ workers, with audit history and undo for supported changes.',
  'Node.js · Express · PostgreSQL · Prisma · Redis · BullMQ · Gemini',
  'Architecture & safety policies','https://github.com/SahilSameer18/InForge#%EF%B8%8F-key-architectural-pillars'),
 ('prepstack','PrepStack','https://github.com/SahilSameer18/prepstack','https://prepstack-ss.vercel.app/',
  '**A study plan built to survive a missed week.** PrepStack creates deterministic, time-budgeted interview plans with spaced reviews and recoverable schedules. Its resume-to-job analyzer checks model-cited evidence and calculates scores in server code.',
  'Node.js · Express · MongoDB · Mongoose · Redis · Gemini · React',
  'Engineering decisions','https://github.com/SahilSameer18/prepstack#key-engineering-decisions'),
 ('vaultdrive','VaultDrive','https://github.com/SahilSameer18/vaultDrive','https://vaultdrive-s.vercel.app/',
  '**Files go straight to cloud storage.** VaultDrive uses signed direct-to-Cloudinary uploads, quota reservations and retry-safe confirmation. It also supports controlled file sharing, refresh-token rotation, nested folders and recoverable trash.',
  'Node.js · Express · PostgreSQL · Prisma · Cloudinary · React',
  'Deployment & operations','https://github.com/SahilSameer18/vaultDrive/blob/main/docs/DEPLOYMENT.md')]
for slug,name,source,demo,desc,stack,label,docs in projects:
 out+=linked_image(slug,'Explore '+name+' source code',source,'100%',True)+'\n\n'
 out+=f'### {name}\n\n{desc}\n\n{stack}\n\n'
 out+=f'[**Source ↗**]({source}) &nbsp; · &nbsp; [**Live app ↗**]({demo}) &nbsp; · &nbsp; [{label} ↗]({docs})\n\n'
out+='''<sub>Hosted demos may take longer on the first request while their backend wakes up.</sub>

**Also built: [mindMesh ↗](https://github.com/SahilSameer18/mindMesh)** — a collaborative knowledge canvas with Socket.IO room synchronization, transcript-linked AI extraction and meeting synthesis. [Live app ↗](https://mindmesh-s.vercel.app/) · [Architecture ↗](https://github.com/SahilSameer18/mindMesh/blob/main/ARCHITECTURE.md)

## Technical toolkit

**Backend & messaging**  
Node.js · Express · REST APIs · BullMQ · Google Cloud Pub/Sub · Socket.IO

**Data & storage**  
PostgreSQL · MongoDB · Redis · Prisma · Mongoose · Cloudinary

**Security & AI integration**  
JWT · OAuth 2.0 · Zod · Gemini API · Groq API · Structured output validation

**Product & delivery**  
JavaScript · C++ · React · Tailwind CSS · Git · Postman · Vercel · Render

**Testing**  
Node.js test runner · Vitest · Playwright · Supertest

## Current focus

Java, system design, database consistency and reliable asynchronous systems.

---

<div align="center">

**Good software earns trust at the edges.**

[Portfolio](https://sahil-sameer-portfolio.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/sahil-sameer-siddique/) · [sahilsameer.dev18@gmail.com](mailto:sahilsameer.dev18@gmail.com)

</div>
'''
(R/'README.md').write_text(out)
print('README generated',len(out))

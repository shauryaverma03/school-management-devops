from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image
import sys, json
from content import TITLE, SECTIONS

ROOT=Path('/Users/shauryaverma/Desktop/school-management-devops-main')
BUILD=ROOT/'.aman-build'; OUT=ROOT/'output/aman'
OUT.mkdir(parents=True,exist_ok=True)
IMG=Path('/var/folders/w9/m_dpvzgn5pn7mh9pwqzk0msh0000gn/T/TemporaryItems/NSIRD_screencaptureui_9H74eY/Screenshot 2026-12-07 at 12.42.53\u202fPM.png')
im=Image.open(IMG)
# Extract the university mark from the user's supplied reference without redrawing it.
im.crop((392,313,634,553)).save(BUILD/'lpu-logo.png')
sys.path.insert(0,'/Users/shauryaverma/.codex/plugins/cache/openai-primary-runtime/documents/26.1205.12249/skills/documents/scripts')
from insert_note import insert_note

def base():
 d=Document(); s=d.sections[0]
 s.page_width=Inches(8.27);s.page_height=Inches(11.69)
 s.top_margin=Inches(.78);s.bottom_margin=Inches(.72)
 s.left_margin=Inches(.85);s.right_margin=Inches(.85)
 s.header_distance=Inches(.32);s.footer_distance=Inches(.3)
 s.different_first_page_header_footer=True
 for n in ['Normal','Title','Heading 1','Heading 2','Caption','Header','Footer']:
  st=d.styles[n];st.font.name='Times New Roman';st.font.color.rgb=RGBColor(0,0,0)
  st.element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman')
 d.styles['Normal'].font.size=Pt(12)
 d.styles['Normal'].paragraph_format.line_spacing=1.18
 d.styles['Normal'].paragraph_format.space_after=Pt(8)
 for n,size in [('Heading 1',17),('Heading 2',13)]:
  d.styles[n].font.size=Pt(size);d.styles[n].font.bold=True
  d.styles[n].paragraph_format.space_after=Pt(10)
  d.styles[n].paragraph_format.keep_with_next=True
 h=s.header.paragraphs[0];h.text='INT333  DevOps Advance Configuration Management'
 h.style='Header';h.runs[0].font.size=Pt(9)
 f=s.footer.paragraphs[0];f.alignment=WD_ALIGN_PARAGRAPH.RIGHT
 r=f.add_run('Aman  12320294     ');r.font.size=Pt(9)
 field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE');f._p.append(field)
 d.core_properties.author='Aman';d.core_properties.title=TITLE
 d.core_properties.subject='INT333 project documentation'
 return d

def cp(d,text,size=13,bold=False,after=9,before=0,font='Arial'):
 p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER
 p.paragraph_format.space_after=Pt(after);p.paragraph_format.space_before=Pt(before)
 p.paragraph_format.line_spacing=1.05
 r=p.add_run(text);r.font.name=font;r.font.size=Pt(size);r.bold=bold
 return p

def cover(d,kind):
 cp(d,'INT333: DEVOPS ADVANCE\nCONFIGURATION MANAGEMENT',18,True,18)
 cp(d,'By',12,False,8)
 cp(d,'Lovely Professional University',15,False,12)
 p=d.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER
 p.paragraph_format.space_after=Pt(14)
 p.add_run().add_picture(str(BUILD/'lpu-logo.png'),width=Inches(1.55))
 cp(d,kind,17,True,15)
 cp(d,TITLE,17,True,17)
 cp(d,'Submitted in partial fulfillment of the requirements\nfor the award of the degree of',12,False,12)
 cp(d,'B.Tech\n(Computer Science Engineering)',14,True,14)
 cp(d,'Submitted to: Manpreet Kaur',13,True,14)
 cp(d,'LOVELY PROFESSIONAL UNIVERSITY\nPHAGWARA, PUNJAB',13,True,17)
 cp(d,'SUBMITTED BY: Aman',14,True,9)
 cp(d,'Registration Number: 12320294',13,True,9)
 cp(d,'December 2026',12,True,0)

def para(d,text):
 p=d.add_paragraph(text);p.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
 return p

def table(d,rows,widths=None):
 t=d.add_table(rows=0,cols=len(rows[0]));t.autofit=False
 if widths:
  for c,w in zip(t.columns,widths):c.width=Inches(w)
 for idx,row in enumerate(rows):
  cells=t.add_row().cells
  for j,val in enumerate(row):
   if widths:cells[j].width=Inches(widths[j])
   p=cells[j].paragraphs[0];p.paragraph_format.space_after=Pt(4);p.paragraph_format.space_before=Pt(4);p.paragraph_format.line_spacing=1.05
   r=p.add_run(val);r.font.size=Pt(10.5);r.bold=idx==0
   tcPr=cells[j]._tc.get_or_add_tcPr()
   borders=OxmlElement('w:tcBorders')
   for edge in ['top','left','bottom','right']:
    b=OxmlElement('w:'+edge);b.set(qn('w:val'),'single');b.set(qn('w:sz'),'4');b.set(qn('w:color'),'D9D9D9');borders.append(b)
   tcPr.append(borders)
   if idx==0:
    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'EAEAEA');tcPr.append(sh)
  pr=t.rows[-1]._tr.get_or_add_trPr();cant=OxmlElement('w:cantSplit');pr.append(cant)
  if idx==0:
   rep=OxmlElement('w:tblHeader');pr.append(rep)
 return t

def code(d,text):
 p=d.add_paragraph();p.paragraph_format.line_spacing=1.0;p.paragraph_format.space_after=Pt(8)
 r=p.add_run(text);r.font.name='Courier New';r.font.size=Pt(9.5)

def save_notes(d,path,notes):
 d.save(path)
 for marker,source in notes:
  tmp=BUILD/'note-stage.docx'
  insert_note(str(path),str(tmp),'footnote',marker,source)
  tmp.replace(path)

def chapter(d,title,paragraphs,rows=None,sources=None,notes=None,code_text=None):
 d.add_page_break();d.add_heading(title,level=1)
 for i,txt in enumerate(paragraphs):
  p=para(d,txt)
  if i==0 and sources:
   marker='[[NOTE'+str(len(notes)+1)+']]';p.add_run(marker);notes.append((marker,sources))
 if rows:table(d,rows,[2.0,4.57])
 if code_text:code(d,code_text)

report=base();cover(report,'A Project Report');notes=[]
chapter(report,'Abstract and report scope',[
 'This project studies the deployment of a synthetic school attendance application using Terraform-managed AWS infrastructure. The application uses FastAPI, a browser interface and a relational database. Its attendance workflow checks teacher assignment and class membership, rejects duplicate records and commits attendance with an audit event. Docker Compose supports a local PostgreSQL deployment, while Kubernetes manifests describe the intended K3s workload.',
 'Terraform defines the network, access permissions, EC2 node and S3 database-backup destination. The report gives particular attention to variables, provider constraints, resource dependencies, bootstrap behavior, state and the handoff between provisioning and application deployment. It distinguishes the Terraform-managed cloud foundation from the scripts and Kubernetes resources that manage the application.',
 'The local test suite ran on 7 December 2026 and reported seven passing tests with thirteen warnings against its default SQLite test database. Earlier local checks observed the frontend, readiness endpoint and authenticated class-list response. These results provide limited local evidence. They do not establish a successful AWS deployment, hosted pipeline, PostgreSQL integration run or measured disaster recovery outcome.',
 'The current system contains one combined application backend. The document therefore presents a two-service architecture, Terraform-to-Ansible handoff, Puppet experiment and Nagios checks as proposed extensions. It does not claim full syllabus coverage. The documentation follows the supplied INT333 syllabus and identifies the evidence Aman should collect before making stronger implementation claims.',
 'Documentation note: AI assistance supported source review and preparation of these materials. Aman should review the technical content, reproduce the demonstrations and follow the institution\'s disclosure requirements. No signed declaration, faculty approval or unperformed experiment is asserted.'
],sources='Reviewed project source at revision 451572c; tests/test_api.py; local pytest output, 7 December 2026; supplied INT333 syllabus.',notes=notes)
report.add_page_break();report.add_heading('Contents',level=1)
rows=[['Section','Page'],['Abstract and report scope','2']]
rows += [[f'{i:02d}  {s["title"]}',str(i+3)] for i,s in enumerate(SECTIONS,1)]
rows += [['Glossary','34'],['References: project evidence','35'],['References: course and technical guidance','36']]
t=table(report,rows,[5.95,.62])
for row in t.rows:
 for cell in row.cells:
  for p in cell.paragraphs:
   p.paragraph_format.space_before=Pt(1);p.paragraph_format.space_after=Pt(1)
   for r in p.runs:r.font.size=Pt(9)
for i,s in enumerate(SECTIONS,1):
 chapter(report,f'{i:02d}  {s["title"]}',s['paragraphs'],s['rows'],s['sources'],notes,s['code'])

report.add_page_break();report.add_heading('Glossary',level=1)
table(report,[['Term','Meaning in this project'],
 ['API','HTTP interface used by the browser and test clients'],['Audit event','Record of an attendance action and its actor'],['CI/CD','Automated checks, image release and deployment workflow'],['Container image','Packaged application runtime identified by tag or digest'],['Deployment','Kubernetes controller managing API pod replicas'],['EC2','AWS virtual machine hosting the K3s node'],['HCL','Terraform configuration language'],['IAM role','AWS permissions identity attached to the node through a profile'],['Idempotence','Repeat execution converges without unnecessary changes'],['Ingress','HTTP/TLS routing into Kubernetes services'],['K3s','Kubernetes distribution installed on the EC2 node'],['Liveness','Whether the application process can respond'],['Microservice','Independently deployable business capability'],['Module','Terraform configuration boundary with inputs and outputs'],['Nagios','Course monitoring tool proposed for a later extension'],['Puppet','Course configuration-management tool proposed for a lab'],['Readiness','Whether the API can serve requests with its database'],['Replica','Another running instance of the same workload'],['SSM','AWS Systems Manager used for node access and commands'],['State','Terraform record connecting resource addresses to cloud objects'],['StatefulSet','Kubernetes controller used for the PostgreSQL instance'],['Workspace','Terraform mechanism selecting a separate state instance']],[1.35,5.22])

report.add_page_break();report.add_heading('References: project evidence',level=1)
para(report,'Primary evidence is the supplied project working copy, reviewed at Git revision 451572c on 7 December 2026. Paths below are relative to the project root. File contents support configuration claims; they do not establish successful execution of the configured infrastructure.')
refs=[('1. Application implementation','app/main.py; app/static/index.html; app/static/app.js. Routes, schema, authorization, UI and metrics.'),('2. Automated application checks','tests/test_api.py. Seven local tests passed with thirteen warnings on 7 December 2026 using the default temporary SQLite test database.'),('3. Local/container deployment','Dockerfile; compose.yaml; Caddyfile; scripts/run-local.sh. Image construction and local execution paths.'),('4. Kubernetes definitions','k8s/app.yaml; database.yaml; ingress.yaml; network-policy.yaml; namespace.yaml; kustomization.yaml.'),('5. Terraform implementation','infra/terraform/main.tf; versions.tf; variables.tf; outputs.tf; terraform.tfvars.example; cloud-init.sh.tftpl; .terraform.lock.hcl.'),('6. Delivery and recovery','scripts/deploy-k8s.sh; deploy-ssm.py; k8s-secret.py; backup-k8s.sh; s3-backup.sh; restore-k8s.sh; ci-compose.sh.'),('7. CI and monitoring','.github/workflows/ci.yml; compose.monitoring.yaml; monitoring/prometheus.yml; monitoring/alerts.yml; monitoring/dashboard.json.'),('8. Documentation','README.md and docs/runbook.md. Documentation includes pending evidence and some descriptions that lag behind source changes.')]
for h,b in refs:report.add_heading(h,2);para(report,b)

report.add_page_break();report.add_heading('References: course and technical guidance',level=1)
for h,b in [
 ('9. Course syllabus','Lovely Professional University. INT333: DevOps Advance Configuration Management. Session 2026-27, pages 1-2. Supplied PDF: frmCourseSyllabusIPDownload-8.aspx.pdf. Course units and practicals provide the alignment baseline.'),
 ('10. Terraform state','HashiCorp. “State.” Terraform documentation. Accessed 7 December 2026. https://developer.hashicorp.com/terraform/language/state'),
 ('11. Microservices architecture','Microsoft. “Microservices architecture style.” Azure Architecture Center. Accessed 7 December 2026. https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices'),
 ('12. Ansible playbooks','Ansible Community. “Ansible playbooks.” Accessed 7 December 2026. https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_intro.html'),
 ('13. Nagios documentation','Nagios. “Nagios Documentation.” Accessed 7 December 2026. https://www.nagios.org/documentation/'),
 ('14. Cover reference','User-supplied screenshot dated 7 December 2026. Used for the university mark, cover hierarchy, degree description and supervisor name. Student details and project title follow the approved request.')]:
 report.add_heading(h,2);para(report,b)
para(report,'Evidence interpretation: proposed extensions in Sections 27-29 are design recommendations. Their descriptions do not certify that new services, Ansible roles, Puppet resources or Nagios checks exist in the reviewed repository. No performance benchmark, grading outcome or cloud-deployment success is inferred from these references.')
save_notes(report,OUT/'Aman_12320294_Project_Report.docx',notes)

syn=base();cover(syn,'A Project Synopsis');sn=[]
chapter(syn,'1  Project overview and objectives',[
 'The project applies infrastructure automation to a synthetic school attendance system. Teachers record attendance for assigned classes through a browser interface, while the API checks identity, membership and duplicate entries. Terraform describes the AWS resources needed to host a Kubernetes-based deployment. The proposed academic focus is repeatable provisioning and a clearly explained handoff to application operations.',
 'The problem has two parts. Attendance data needs consistent authorization and transaction rules, and deployment needs an understandable record of infrastructure settings. The application addresses the first through server-side checks and database constraints. The Terraform configuration addresses the second through declared AWS resources, validated inputs and outputs.',
 'The principal objectives are to explain the attendance workflow, provision the cloud foundation through code, distinguish health from readiness, document backup and deployment procedures, and map the implementation honestly to INT333. The scope uses synthetic records and demonstration authentication. It excludes a full institutional identity system and production availability guarantees.',
 'The work is submitted under the approved title by Aman, registration number 12320294, to Manpreet Kaur for INT333 at Lovely Professional University. The report and presentation distinguish completed source features from proposed course extensions.'
],rows=[['Objective','Expected evidence'],['Application correctness','Accepted attendance, denied writes and duplicate rejection'],['Infrastructure explanation','Terraform inputs, dependencies and reviewed plan'],['Operational understanding','Health/readiness behavior and recovery procedure']],sources='app/main.py; tests/test_api.py; infra/terraform/*.tf; supplied INT333 syllabus.',notes=sn)
chapter(syn,'2  Existing implementation and methodology',[
 'FastAPI serves the browser frontend and application routes from a single backend. The database model includes users, classes, students, attendance and audit records. Attendance and its audit event commit within one transaction. A uniqueness rule covers the student, class, date and session, while batch submission uses an all-or-nothing transaction.',
 'The manual local demonstration uses SQLite. Docker Compose uses PostgreSQL, the application and Caddy, publishing HTTPS on localhost port 8443. Kubernetes manifests define two API replicas, one PostgreSQL StatefulSet, persistent storage, ingress and a database NetworkPolicy. Two API replicas represent copies of one application service.',
 'The methodology is to inspect the implementation, validate local behavior, explain infrastructure dependencies and record evidence at each deployment stage. A local pytest run on 7 December 2026 completed with seven passes and thirteen warnings. This result concerns the default SQLite test environment, while cloud and hosted CI execution need separate evidence.',
 'GitHub Actions defines lint, formatting, application checks, PostgreSQL tests, dependency audit, Terraform validation, Compose recovery and Kind checks before image publication. Optional SSM deployment updates an existing workload by image digest and attempts rollback after rollout failure. These are configured capabilities rather than verified hosted results.'
],rows=[['Layer','Technology'],['Application','FastAPI and browser JavaScript'],['Data','PostgreSQL, with SQLite for the manual demo'],['Packaging/orchestration','Docker Compose and Kubernetes/K3s'],['Cloud provisioning','Terraform and AWS'],['Release/operations','GitHub Actions, SSM and monitoring scripts']],sources='app/main.py; Dockerfile; compose.yaml; k8s/*.yaml; .github/workflows/ci.yml; observed local pytest result.',notes=sn)
chapter(syn,'3  Terraform infrastructure design',[
 'Terraform defines one AWS VPC and public subnet, an internet gateway and route table, the node security group, IAM policies and instance profile, an EC2 node and an S3 database-backup bucket. The default region is ap-south-1 and the default instance type is t3.medium. Required inputs include the operator public IPv4 /32 and a pinned K3s release.',
 'The security group admits HTTPS only from the chosen operator address and does not open SSH. The instance requires IMDSv2 and uses an encrypted 30 GiB gp3 root volume. Its IAM role supports SSM and scoped database-backup object access. S3 public access is blocked, versioning and AES256 encryption are configured, and the bucket policy denies insecure transport.',
 'The startup template installs utilities and AWS CLI, starts SSM and installs K3s. Separate scripts and Kubernetes manifests perform the first application deployment. The ingress certificate, hostname resolution, registry access and GitHub deployment-role setup remain explicit prerequisites. Successful resource provisioning alone would not prove application readiness.',
 'No remote backend appears in the current configuration. The application backup bucket is separate from Terraform state. Reusable child modules, environment/workspace demonstrations and protected remote state form proposed improvements. The first cloud demonstration should retain real plan/apply evidence, outputs and post-startup checks without exposing private values.'
],code_text='terraform init\nterraform fmt -check\nterraform validate\nterraform plan -out=review.tfplan\nterraform apply review.tfplan\nterraform output',sources='infra/terraform/main.tf; versions.tf; variables.tf; outputs.tf; cloud-init.sh.tftpl; HashiCorp, State, https://developer.hashicorp.com/terraform/language/state',notes=sn)
chapter(syn,'4  Course alignment and proposed extensions',[
 'The project currently aligns most strongly with Unit IV on Terraform. The supplied syllabus also names Puppet in Units I-II, Nagios in Unit III and Ansible in Units V-VI. These tools are absent from the reviewed implementation. Existing Prometheus/Grafana configuration demonstrates monitoring concepts but does not complete the specified Nagios practicals.',
 'The PDF does not state a minimum microservice count. If a separately issued teacher requirement expects two business services, the recommended extension separates Student/Class ownership from Attendance ownership. Each service should have its own image, deployment, tests and owned data, with authenticated API communication and controlled dependency-failure handling.',
 'Ansible would consume Terraform outputs and configure the managed server through a deliberately selected connection path. The current HTTPS-only security group means that an ordinary SSH inventory would need additional authorized setup or an SSM-capable transport. Playbooks and roles should show first-run changes and repeat-run convergence.',
 'A separate Puppet experiment can demonstrate manifests, a custom module, facts/templates and master-agent certificate exchange without competing with Ansible over the same resources. Nagios can monitor application readiness through a custom plugin and demonstrate failure/recovery states in its web interface. All these extensions remain proposed until implemented and verified.'
],rows=[['Topic','Implementation status'],['Terraform AWS definitions','Present; actual cloud evidence still needed'],['Two business microservices','Proposed'],['Ansible integration','Proposed'],['Puppet and Nagios','Proposed course demonstrations']],sources='Supplied INT333 syllabus, pages 1-2; repository source; proposed architecture analysis.',notes=sn)
chapter(syn,'5  Deliverables, validation and expected outcome',[
 'The submission package consists of the synopsis, a detailed technical report and a presentation with speaker notes. The report documents the current system, gives Terraform additional attention and records a practical extension plan. The expected academic outcome is an explanation that connects infrastructure resources to application deployment and operational evidence.',
 'Validation should proceed from local behavior to integration and then authorized cloud execution. The existing local test result is seven passes with thirteen warnings. Docker/PostgreSQL recovery, Kind rollout, GitHub publication and AWS deployment require their own runs. No fabricated screenshots, pipeline URLs, image digests, benchmark figures or faculty approvals are included.',
 'The main risks are the single EC2 node, node-dependent database storage, manual backup scheduling, demo authentication and incomplete course-tool coverage. Improvement should begin with data recovery and the Terraform/Ansible handoff, then add service separation if required and course-specific monitoring/configuration experiments. Completion depends on actual implementation and evidence, not on document length.',
 'The project is a suitable Terraform-centered foundation for INT333. Broader alignment will require the proposed tools and demonstrations. Aman should review the documents, reproduce the relevant commands and update the evidence register before final submission. AI assistance supported documentation preparation and should be disclosed according to institutional expectations.'
],rows=[['Milestone','Completion criterion'],['Local verification','Tests and visible attendance workflow'],['Cloud foundation','Reviewed plan, apply outputs and node health'],['Course extensions','Working playbooks, Puppet lab and Nagios checks'],['Final demonstration','Traceable evidence and clear limitations']],sources='Detailed project report; supplied INT333 syllabus; observed local tests. Technical guidance: https://developer.hashicorp.com/terraform/language/state and https://www.nagios.org/documentation/',notes=sn)
save_notes(syn,OUT/'Aman_12320294_Project_Synopsis.docx',sn)
(BUILD/'report_sections.json').write_text(json.dumps(SECTIONS,indent=2))
print('Report sections:',len(SECTIONS),'Words:',sum(len(' '.join(s['paragraphs']).split()) for s in SECTIONS))
print('Documents saved:',OUT)

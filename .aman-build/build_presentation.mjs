import fs from 'node:fs/promises';
import path from 'node:path';
import {Presentation,PresentationFile} from '@oai/artifact-tool';
import {defineLayoutSlot,fillLayoutSlot,addSlideNumber} from '/Users/shauryaverma/.codex/plugins/cache/openai-primary-runtime/presentations/26.1205.12249/skills/presentations/container_tools/native_layout_slots.mjs';
import {makeSpeakerNotesParagraphs,finalizePresentation} from '/Users/shauryaverma/.codex/plugins/cache/openai-primary-runtime/presentations/26.1205.12249/skills/presentations/container_tools/artifact_tool_utils.mjs';

const root='/Users/shauryaverma/Desktop/school-management-devops-main';
const build=path.join(root,'.aman-build');const out=path.join(root,'output/aman');
const skill='/Users/shauryaverma/.codex/plugins/cache/openai-primary-runtime/presentations/26.1205.12249/skills/presentations';
const font='Arial',fontPolicy={basis:'design',families:[font]};
const C={ink:'#18253A',muted:'#4B5868',accent:'#B25414',pale:'#F5EEE6',white:'#FFFFFF',line:'#C7CDD5',dark:'#152339'};
const p=Presentation.create({slideSize:{width:1280,height:720}});
const master=p.masters.add('Academic body');
const layout=p.layouts.add('Technical explanation');layout.setParentLayoutId(master.id);
const titleSlot=defineLayoutSlot(layout,{name:'Title',type:'title',index:0,position:{left:64,top:46,width:1152,height:86},style:{fontFamily:font,fontSize:'32pt',bold:true,color:C.ink}});
addSlideNumber(master,{position:{left:1130,top:659,width:85,height:30},style:{fontFamily:font,fontSize:'11pt',color:C.muted}});
function text(s,name,value,x,y,w,h,size=20,color=C.ink,bold=false){const sh=s.shapes.add({name,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{style:'solid',fill:'none',width:0}});sh.text=value;sh.text.style={fontFamily:font,fontSize:`${size}pt`,color,bold};return sh;}
function slide(title,cues,sources){const s=p.slides.add({layoutId:layout.id});s.background.fill='#FAF9F6';fillLayoutSlot(s,titleSlot,title);s.speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources});return s;}
function rows(s,data){data.forEach(([label,body],i)=>{let y=176+i*111;text(s,`Label ${i}`,label,64,y,318,87,20,C.accent,true);text(s,`Explanation ${i}`,body,408,y,800,94,20,C.muted);});}
function box(s,label,x,y,w=230,h=105){const q=s.shapes.add({name:label,geometry:'rect',position:{left:x,top:y,width:w,height:h},fill:C.pale,line:{style:'solid',fill:C.accent,width:1.4}});q.text=label;q.text.style={fontFamily:font,fontSize:'20pt',bold:true,color:C.ink,alignment:'center',verticalAlignment:'middle'};return q;}
function arrow(s,x,y,w,h=0){return s.shapes.add({name:'Flow connector',geometry:'connector',kind:'straight',position:{left:x,top:y,width:w,height:h},line:{style:'solid',fill:C.muted,width:2},tail:{type:'triangle',width:'med',length:'med'}});}
const sources={app:'Project source: app/main.py and tests/test_api.py.',tf:'Project source: infra/terraform/main.tf, variables.tf, versions.tf and outputs.tf.',k8s:'Project source: k8s/app.yaml, database.yaml and ingress.yaml.',syllabus:'Supplied INT333 syllabus, session 2026-27, pages 1-2.'};

const cover=p.slides.add();cover.background.fill=C.white;
text(cover,'Course','INT333: DEVOPS ADVANCE\nCONFIGURATION MANAGEMENT',64,46,900,100,23,C.ink,true);
text(cover,'Title','School Attendance Management',64,216,1120,90,38,C.ink,true);
text(cover,'Subtitle','Automated AWS Deployment Using Terraform',64,320,1100,100,25,C.accent);
const logo=await fs.readFile(path.join(build,'lpu-logo.png'));cover.images.add({blob:logo.buffer.slice(logo.byteOffset,logo.byteOffset+logo.byteLength),contentType:'image/png',fit:'contain',position:{left:1060,top:35,width:140,height:140}});
text(cover,'Author','Aman\nRegistration Number: 12320294',64,478,650,92,20,C.ink,true);
text(cover,'Institution','Lovely Professional University\nSubmitted to: Manpreet Kaur',64,590,900,72,16,C.muted);
text(cover,'Date','December 2026',990,630,225,36,14,C.muted).text.italic=true;
cover.speakerNotes.text=makeSpeakerNotesParagraphs({cues:['Introduce yourself as Aman, registration number 12320294. Explain that the project uses a synthetic attendance application to demonstrate infrastructure automation.','Spend most of the talk on Terraform, then identify the course extensions that remain proposed.'],sources:['Project repository reviewed at revision 451572c.','User-supplied academic cover reference and approved student/supervisor details.']});

let s=slide('Application purpose',["Describe a teacher selecting a class, date and session, then marking attendance. Explain why unauthorized and duplicate writes matter.","The app uses synthetic records. A valid token does not automatically allow a teacher to write to another teacher's class."],[sources.app]);
rows(s,[['Teacher workflow','Choose a class and record present or absent values.'],['Integrity','Class membership and teacher assignment control writes.'],['Records','Attendance and its audit event share a database transaction.'],['Demonstration','CSV export, readiness, metrics and permission checks.']]);

s=slide('Current deployment architecture',['Read the request path left to right. Local Compose uses Caddy, while the intended AWS/K3s path uses Traefik ingress.','Two API replicas share one EC2 node. This improves some workload recovery but does not survive node loss. The manual local demo uses SQLite.'],[sources.k8s,'compose.yaml; Caddyfile; scripts/run-local.sh.']);
box(s,'Browser / operator',64,220,245);arrow(s,309,272,50);box(s,'HTTPS ingress',359,220,245);arrow(s,604,272,50);box(s,'FastAPI',654,220,245);arrow(s,899,272,50);box(s,'PostgreSQL',949,220,265);
text(s,'Local path','Local Compose: Caddy on localhost:8443',64,398,1100,55,22,C.accent,true);
text(s,'Cloud path','AWS design: one EC2 node running K3s and Traefik',64,475,1100,60,22,C.ink);
text(s,'Storage implication','Database persistence still depends on the selected storage backing',64,558,1100,62,19,C.muted);

s=slide('Implemented scope and proposed work',['Make the scope explicit so proposed course features are not mistaken for completed implementation.','A database container and proxy are supporting services. The reviewed business application remains one combined backend.'],[sources.app,sources.syllabus]);
text(s,'Panel heading','Current implementation',64,172,535,60,23,C.ink,true);text(s,'Panel heading','Proposed extensions',670,172,535,60,23,C.ink,true);
text(s,'Current scope','FastAPI attendance backend\n\nDocker and Kubernetes definitions\n\nAWS Terraform configuration\n\nTests and release workflow',64,260,530,345,21,C.muted);
text(s,'Future scope','Two independent business services\n\nTerraform and Ansible integration\n\nPuppet configuration lab\n\nNagios monitoring demonstration',670,260,535,345,21,C.muted);

s=slide('Terraform resource ownership',['Terraform creates the AWS foundation. The bootstrap installs K3s, while manifests and scripts deploy the actual application.','The repository uses a single root module. It does not provision EKS, RDS or an AWS load balancer.'],[sources.tf,'infra/terraform/cloud-init.sh.tftpl; scripts/deploy-k8s.sh.']);
rows(s,[['Network','VPC, public subnet, internet gateway and routing.'],['Compute','EC2 instance with a rendered K3s startup script.'],['Access','Security group, node IAM role and instance profile.'],['Backups','S3 bucket with versioning, encryption and access controls.']]);

s=slide('Terraform files and required inputs',['Terraform reads the .tf files as one module. Filenames organize the code rather than determine execution order.','admin_cidr needs a real operator IPv4 /32. K3s validation checks release syntax, not support or availability. The example values need review.'],[sources.tf,'infra/terraform/terraform.tfvars.example; .terraform.lock.hcl.']);
rows(s,[['versions.tf','Terraform >= 1.6 and < 2.0, AWS provider ~> 6.0.'],['variables.tf','Region, project name, operator IP, instance type and K3s release.'],['main.tf','Resource definitions and dependency references.'],['outputs.tf','Instance ID, public IP, backup bucket and SSM command.']]);

s=slide('AWS network configuration',['Explain why the subnet is public: it has an internet-gateway route and public address assignment. Security-group rules still limit inbound access.','The design uses one subnet in one availability zone. There is no private subnet or NAT gateway in the current source.'],[sources.tf]);
rows(s,[['VPC','10.20.0.0/16 with DNS support and hostnames.'],['Subnet','10.20.1.0/24 in the first available availability zone.'],['Internet route','0.0.0.0/0 through the internet gateway.'],['Node placement','Public IPv4 assignment supports the intended access path.']]);

s=slide('IAM and security controls',['Separate the node role, operator provisioning identity and GitHub deployment role. These are different permissions contexts.','SSM avoids opening SSH in this design. The human initiating a session still needs authorization.'],[sources.tf]);
rows(s,[['Security group','Inbound TCP 443 from admin_cidr. All outbound traffic allowed.'],['Node permissions','SSM managed policy and scoped backup object access.'],['Instance protection','IMDSv2 required and encrypted 30 GiB gp3 root storage.'],['S3 protection','Public access blocked, AES256 encryption and HTTPS-only policy.']]);

s=slide('EC2 startup and replacement behavior',['The startup script installs AWS CLI, starts SSM and installs the pinned K3s release with secrets encryption. It does not deploy the application.','A changed AMI or startup script may replace the node. Protect and restore database data before relying on node replacement.'],[sources.tf,'infra/terraform/cloud-init.sh.tftpl.']);
rows(s,[['AMI selection','Latest matching Canonical Ubuntu 24.04 amd64 image.'],['Startup template','templatefile injects the chosen K3s version into user data.'],['Cluster setup','K3s secrets encryption and kubeconfig permissions of 600.'],['Lifecycle','user_data_replace_on_change can trigger node replacement.']]);

s=slide('Terraform dependencies',['The subnet reference to the VPC ID creates an implicit dependency. The EC2 resource also has explicit prerequisites for routing and SSM policy attachment.','A dependency graph orders operations. It does not establish that cloud-init or K3s has become healthy.'],[sources.tf]);
text(s,'Code example','resource "aws_subnet" "public" {\n  vpc_id = aws_vpc.main.id\n  # Other settings omitted\n}',64,190,1152,180,22,C.accent);
text(s,'Dependency meaning','The subnet needs the VPC identity before Terraform can create it',64,420,1120,85,25,C.ink,true);
text(s,'Explicit prerequisites','The node also depends on route-table association and SSM policy attachment',64,545,1120,75,20,C.muted);

s=slide('State, modules and workspaces',['Terraform state records resource mappings. The application backup bucket is not automatically a Terraform backend.','The current root module has no remote backend block. Child modules, workspace demonstrations and remote state remain improvement work. Environment naming must prevent bucket collisions.'],[sources.tf,'.gitignore.','HashiCorp, State: https://developer.hashicorp.com/terraform/language/state']);
rows(s,[['State today','Local default backend. State and plans are ignored by Git.'],['Backup bucket','Stores database backups under database/.'],['Modules','One root module. Reusable child modules are proposed.'],['Workspaces','Environment inputs and separate-state evidence still needed.']]);

s=slide('Terraform execution workflow',['Explain each command as a future procedure, not a log of an AWS run performed for this report. Edit the real operator address and verified release first.','Review replacements and data impact before applying. Keep plans and state private. The current report does not claim a successful cloud apply.'],[sources.tf]);
text(s,'Commands','terraform init\nterraform fmt -check\nterraform validate\nterraform plan -out=review.tfplan\nterraform apply review.tfplan\nterraform output',64,177,710,410,23,C.ink);
text(s,'Workflow purpose','Prepare providers\n\nCheck configuration\n\nReview proposed changes\n\nApply and inspect outputs',820,182,390,415,21,C.accent);

s=slide('First application deployment',['Use Terraform outputs to connect to the node after bootstrap. Configure kubeconfig and securely supply app settings.','school.local resolution, school-tls and registry access need explicit setup. Later CI updates assume school-api already exists.'],['scripts/deploy-k8s.sh; scripts/k8s-secret.py; k8s/ingress.yaml; scripts/deploy-ssm.py.']);
rows(s,[['1  Bootstrap checks','SSM online, cloud-init complete and K3s healthy.'],['2  Deployment inputs','Repository assets, kubeconfig, secrets and reachable image.'],['3  Initial workload','Apply manifests, wait for database and API rollouts.'],['4  Verification','Configure TLS/hostname and check application behavior.']]);

s=slide('CI/CD release and rollback',['The pipeline defines checks in both SQLite and PostgreSQL contexts, then exercises a Kind deployment and publishes a digest on main.','The optional OIDC/SSM job restores the previous image when rollout fails. Database compatibility is a separate rollback concern. No hosted success is claimed.'],['.github/workflows/ci.yml; scripts/deploy-ssm.py; scripts/ci-compose.sh.']);
rows(s,[['Verify','Lint, API tests, audit, Terraform validation and Compose checks.'],['Kubernetes','Kind rollout, smoke requests and pod replacement.'],['Publish','GHCR image with a commit tag and recorded digest.'],['Deploy','Optional OIDC/SSM update and image rollback attempt.']]);

s=slide('Observed local verification',['State the actual environment: default temporary SQLite database, .venv/bin/python -m pytest -q, executed 7 December 2026.','Warnings concern the test-client integration and the SQLite date adapter. Local passes do not prove cloud, Docker or hosted CI health.'],['tests/test_api.py; observed local pytest output, 7 December 2026.']);
text(s,'Observed result','7 tests passed',64,175,1100,135,48,C.accent,true);
text(s,'Result qualification','13 warnings in the local SQLite test run',64,327,1100,70,23,C.muted);
text(s,'Coverage','Permissions, membership, duplicate conflicts, batch atomicity, exports, metrics and readiness behavior',64,442,1120,105,24,C.ink);
text(s,'Pending execution','Cloud provisioning, hosted pipeline and deployment recovery need separate evidence',64,583,1120,63,18,C.muted);

s=slide('Monitoring and data recovery',['Describe health and readiness as different questions. Readiness queries the database, whereas liveness checks process response.','Prometheus and Grafana are configured for Compose. Nagios remains a course extension. Backups are manual and restore success needs a real drill.'],['app/main.py; compose.monitoring.yaml; monitoring/alerts.yml; scripts/backup-k8s.sh; scripts/restore-k8s.sh.']);
rows(s,[['Process and dependency','/health for liveness and /ready for database connectivity.'],['Metrics','Request counters, latency histograms and request IDs.'],['Backups','SQL dump and upload to the protected S3 bucket.'],['Recovery','Pause API writes, restore data and verify records plus readiness.']]);

s=slide('INT333 course alignment',['The syllabus covers Puppet, Nagios, Terraform and Ansible. Docker and Kubernetes add useful context but do not replace the named tools.','The PDF does not prescribe a minimum microservice count. Any separate teacher instruction must be treated as an additional condition.'],[sources.syllabus,'Reviewed repository tree.']);
rows(s,[['Terraform','Strong configuration foundation, with cloud evidence still needed.'],['Ansible','Inventory, playbooks and Terraform handoff remain proposed.'],['Puppet and Nagios','Course-specific demonstrations remain proposed.'],['Advanced topics','Child modules, workspaces and state handling need a demonstration.']]);

s=slide('Proposed two-service design',['This diagram is a future design. The current code runs one combined application service with replicas.','Student/Class owns roster and assignments. Attendance owns attendance and its audit records. Use separate data ownership and demonstrate independent deployments.'],['Proposed extension based on app/main.py.','Microsoft, Microservices architecture style: https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices']);
text(s,'Proposal status','Proposed extension',64,160,1120,50,21,C.accent,true);
box(s,'Student/Class Service',64,280,450,125);arrow(s,514,342,220);box(s,'Attendance Service',734,280,480,125);
text(s,'API contract','Membership and assignment API',460,225,390,55,18,C.muted);
text(s,'Student ownership','Roster and teacher assignments\nSeparate image and deployment',64,455,455,110,22,C.ink);
text(s,'Attendance ownership','Attendance and audit transaction\nSeparate image and deployment',734,455,480,110,22,C.ink);

s=slide('Extension and evidence roadmap',['Prioritize the syllabus gap rather than adding tool names without a working experiment. A separate Puppet lab avoids overlap with Ansible resource ownership.','For Ansible, choose an explicit connection path because SSH is not open in the current security group. Record first and repeat-run outcomes.'],[sources.syllabus,'Proposed project extension and evidence plan.']);
rows(s,[['Ansible integration','Consume Terraform outputs, deploy through roles and verify convergence.'],['Course demonstrations','Puppet module/master-agent lab and Nagios plugin with recovery.'],['Data and availability','Test off-node restore and review node replacement risk.'],['Submission evidence','Actual plan, deployment, image digest and failure/recovery records.']]);

s=slide('Viva questions and closing points',['Practice answering what each tool owns, what state contains and what local tests prove.','Closing: Terraform provides the AWS foundation. The current application is a useful local demo, while wider course coverage requires the proposed extensions and genuine execution evidence.'],[sources.tf,sources.app,sources.syllabus]);
rows(s,[['Why Terraform?','Reviewable infrastructure definitions and plans before changes.'],['Why two replicas?','Workload redundancy within one node, with node risk remaining.'],['Is S3 the state backend?','The configured S3 bucket stores database backups.'],['What remains?','Two-service separation if required, course tools and verified cloud evidence.']]);

await fs.mkdir(path.join(build,'slides'),{recursive:true});
const draft=path.join(build,'Aman_presentation_draft.pptx');
await (await PresentationFile.exportPptx(p)).save(draft);
for(let i=0;i<p.slides.items.length;i++){
 const image=await p.export({slide:p.slides.items[i],format:'png',scale:1});
 await fs.writeFile(path.join(build,'slides',`slide-${i+1}.png`),new Uint8Array(await image.arrayBuffer()));
}
const result=await finalizePresentation({workspaceDir:root,candidatePath:draft,finalPath:path.join(out,'Aman_12320294_Project_Presentation.pptx'),pythonExecutable:'/Users/shauryaverma/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3',integrityValidatorPath:path.join(skill,'container_tools/inspect_presentation_package_integrity.py'),layoutValidatorPath:path.join(skill,'container_tools/inspect_presentation_layout_geometry.py'),layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry'],fontPolicy,verifyArtifactToolImport:true,receiptPath:path.join(build,'ppt-validation.json')});
console.log(JSON.stringify({slides:p.slides.items.length,result}));

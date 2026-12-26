---
name: file-permissions
description: "Testing for File Permissions (WSTG-CONF-07; WSTG 4.2 WSTG-CONF-09): attack surface, manual and automated testing, response analysis, verification, false positives and remediation. Use during authorized web application security assessments."
---

# File Permissions

> Part of **[06 Configuration and Deployment Management](../SKILL.md)**. Authorized testing only — read the [rules of engagement](../../../CLAUDE.md) first.

## 1. Objective

- Review and identify any rogue file permissions on the host filesystem, in container images/filesystems, and on cloud storage objects.
- Assess whether Kubernetes volume mounts and `securityContext` settings enforce least-privilege access to files and secrets.
- Identify secrets stored with overly broad permissions, wherever they are held (filesystem, container image, orchestration secret store, cloud secrets manager export, CI artifacts).

## 2. WSTG References

- **WSTG (latest):** WSTG-CONF-07 — https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/07-File_Permissions/
- **WSTG 4.2:** WSTG-CONF-09 — Test File Permission
- **Checklist:** [master WSTG checklist](../../../checklists/wstg-checklist.md)
- **4.2 ID map:** [dev ↔ 4.2 mapping](../../../references/wstg-4.2-mapping.md)
- **Report template:** [vulnerability finding](../../../templates/finding.md)

## 3. Technical Background

When a resource is given a permissions setting that provides access to a wider range of actors than required, it could lead to the exposure of sensitive information, or the modification of that resource by unintended parties. This is especially dangerous when the resource is related to program configuration, execution, or sensitive user data.

A clear example would be an executable file that can be run by unauthorized users. For another example, consider account information or a token value used to access an API. These are increasingly seen in modern web services and microservices, and may be stored in a configuration file that has world-readable permissions by default upon installation. Such sensitive data could be exposed either by malicious internal actors within the host system or by remote attackers. The latter may have compromised the service through other vulnerabilities, while gaining only normal user privileges.

## 4. Attack Surface

- Web/app server, TLS, and platform defaults; admin consoles and management ports.
- Security response headers (HSTS, CSP, cache controls), allowed HTTP methods.
- Backup/old files, cloud storage, subdomains pointing at unclaimed services.

## 5. Prerequisites

- Authorization to probe infrastructure and send non-standard requests/methods.
- `curl`, `nmap`, `testssl.sh`/`sslscan`, `nuclei`, and a proxy (Burp/ZAP).
- Confirmation of which hosts are production vs staging.

## 6. Testing Methodology

1. Confirm scope and authorization (see the rules of engagement).
2. Map the attack surface for this test (§4).
3. Test manually, one variable at a time (§7).
4. Extend coverage with tooling (§8).
5. Verify and remove false positives (§11–12).
6. Assess impact and report with evidence (§15).

## 7. Manual Testing

### Traditional OS/Filesystem Permissions

In Linux, use `ls` command to check the file permissions. Alternatively, `namei` can also be used to recursively list file permissions.

`$ namei -l /PathToCheck/`

The files and directories that require file permission testing can include, but are not limited to, the following:

- Web files/directory
- Configuration files/directory
- Sensitive files(encrypted data, password, key)/directory
- Log files(security logs, operation logs, admin logs)/directory
- Executables(scripts, EXE, JAR, class, PHP, ASP)/directory
- Database files/directory
- Temp files/directory
- Upload files/directory

### Container Filesystem Permissions

Container images frequently bake in overly broad permissions on files that end up owned by root or world-writable/readable inside the running container:

- Inspect the image build for permission-widening instructions: `docker history --no-trunc <image>` and review the `Dockerfile` for `COPY`/`ADD` without a following `chmod`/`chown`, or `RUN chmod -R 777 ...` used to work around permission errors.
- From a running container (or `docker exec`), check for world-writable files outside of expected temp paths: `find / -perm -0002 -type f 2>/dev/null`. Omit `-xdev` here, unlike on a host scan, since sensitive files are often on a mounted volume/PVC rather than the container's own root filesystem. A mounted volume's permissions are set by the host or orchestrator at mount time and can differ from, and override, whatever the image's own layers specify for that path, so the two need to be checked separately: image-layer permissions via `docker history`/layer inspection (see above), and mounted-volume permissions via this `find` run against the live container.
- Check whether the container runs as root by default (`docker inspect --format '{{.Config.User}}' <image>` empty or `0` means root) - a root process combined with a writable bind-mounted host path is a common escalation route.
- Check secrets or config baked into image layers with permissive modes: `docker history` plus extracting layers (e.g. via `dive` or `docker save` + `tar`) to confirm files like `/app/.env` or key material are not `644`/`666` when they should be `600` and root-only.

### Kubernetes Volume Mounts and securityContext

- Review Pod/Deployment specs for `securityContext.fsGroup`, `runAsUser`, `runAsNonRoot`, and `readOnlyRootFilesystem` - absence of these often means volumes and the root filesystem are writable by more processes/users than necessary.
- Check mounted `Secret` and `ConfigMap` volumes for an explicit `defaultMode` (octal file mode); the Kubernetes default (`0644`) makes secret files group/world-readable inside the pod. Confirm sensitive mounts set a tighter mode (e.g. `0400` or `0440`) via `defaultMode` or per-item `mode`.
- For `hostPath` volumes, confirm the mounted host directory's own permissions and that the container's UID/GID (from `securityContext`) does not grant broader access than intended on the host.
- Review `automountServiceAccountToken` and whether the projected service-account token volume is more widely readable/mountable than needed by the workload.
- `kubectl auth can-i --list --as=system:serviceaccount:<ns>:<sa>` helps confirm the effective access tied to a pod's identity is not broader than the file/volume permissions imply.

#### SecurityContext and Container-Hardening Checklist

The fields above are the permission-specific subset of a broader `securityContext`/container-hardening review. The following checklist covers the fields most often left at their insecure default, for use as a compact reference across container and Kubernetes testing in this section and in [Application Platform Configuration](https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/02-Application_Platform_Configuration/#container-images):

| Field/setting | Insecure default | What to check |
|---|---|---|
| `runAsNonRoot` / container `USER` | Unset; container runs as root (UID 0) | Pod spec `securityContext.runAsNonRoot: true` and `runAsUser` set to a non-zero UID, or `docker inspect --format '{{.Config.User}}' <image>` non-empty and non-zero. |
| `readOnlyRootFilesystem` | Unset; root filesystem writable | Pod spec sets `readOnlyRootFilesystem: true`, with any paths the process genuinely needs to write mounted as separate volumes. |
| `allowPrivilegeEscalation` | Unset; defaults to allowing escalation | Pod spec sets `allowPrivilegeEscalation: false`. |
| `privileged` | Unset; container is not privileged by default, but check explicit opt-in | Confirm `privileged: true` is not set except where genuinely required (rare for application workloads). |
| Linux capabilities | Container keeps the full default capability set | Pod spec `capabilities.drop: ["ALL"]`, with only the specific capabilities the workload needs re-added via `capabilities.add`. |
| `seccompProfile` | Unset on older clusters; unconfined | Pod or container `securityContext.seccompProfile.type: RuntimeDefault` (or a stricter custom profile). |
| Host namespaces (`hostNetwork`, `hostPID`, `hostIPC`) | Unset; namespaces are isolated by default, but check explicit opt-in | Confirm none of these are set to `true` unless the workload genuinely needs host-level access. |
| Volume `defaultMode` / image layer permissions | Covered above under filesystem and volume permissions | See [Container Filesystem Permissions](#container-filesystem-permissions) and [Kubernetes Volume Mounts and securityContext](#kubernetes-volume-mounts-and-securitycontext) above. |

As with the other checks in this document, treat a missing/insecure setting as a candidate finding to confirm against the workload's actual behavior (for example, an unnecessary capability that the running process doesn't actually use is still worth flagging, but demonstrating it is exploitable, such as via a container breakout using a retained capability, is a stronger finding than the configuration observation alone).

### Cloud Object ACLs and IAM

Cloud storage misconfigurations are a direct analogue of file permissions and should be tested the same way:

- AWS S3: check bucket and object ACLs and bucket policies for public or overly broad grants: `aws s3api get-bucket-acl --bucket <name>`, `aws s3api get-bucket-policy --bucket <name>`, and confirm S3 Block Public Access settings are enabled unless explicitly required otherwise.
- Azure Blob Storage: check container public access level (`Private`/`Blob`/`Container`) and any SAS tokens with excessive scope or long expiry: `az storage container show-permission`.
- GCP Cloud Storage: check bucket/object IAM bindings and legacy ACLs for `allUsers`/`allAuthenticatedUsers`: `gsutil iam get gs://<bucket>`.
- In all cases, distinguish "publicly readable by design" (e.g. static site assets) from unintended exposure of configuration, backups, or credentials - the same distinction as file-permission review on a filesystem.

### Secrets Stored With Overly Broad Permissions

Regardless of where secrets live (filesystem, container image, Kubernetes `Secret`, cloud secrets manager export, CI artifact), verify:

- File-based secrets (`.env`, private keys, service-account JSON, kubeconfig) are not group/world-readable (`600`/`400` and owned by the intended user/service account only).
- Secrets are not committed into container image layers or accessible via `docker history`/layer inspection even if removed in a later layer.
- Secrets pulled into CI build artifacts or logs do not end up in world-readable build caches or artifact storage with default (often permissive) ACLs.

## 8. Automated Testing

- [Windows AccessEnum](https://learn.microsoft.com/en-us/sysinternals/downloads/accessenum)
- [Windows AccessChk](https://learn.microsoft.com/en-us/sysinternals/downloads/accesschk)
- [Linux namei](https://linux.die.net/man/1/namei)
- [dive - Docker image layer/permission explorer](https://github.com/wagoodman/dive)
- [kube-bench - CIS Kubernetes Benchmark scanner](https://github.com/aquasecurity/kube-bench)
- [ScoutSuite - Multi-cloud security auditing (AWS/Azure/GCP)](https://github.com/nccgroup/ScoutSuite)
- [Prowler - AWS/Azure/GCP security assessment](https://github.com/prowler-cloud/prowler)

Supporting tools for this area: `nmap` (ports/services), `testssl.sh`/`sslscan` (TLS), `nuclei` (misconfig templates), `curl -I` (headers/methods).

## 9. Practical Examples

No standalone examples; apply the payloads/requests from Manual Testing to the specific endpoints in scope, using authorized or deliberately vulnerable targets (DVWA, Juice Shop, WebGoat, PortSwigger labs).

## 10. Response Analysis

- Distinguish server defaults from deliberate hardening; check headers on multiple endpoints.
- For TLS, map findings to the protocol/cipher actually negotiated, not just what is offered.

## 11. Vulnerability Verification

- Reproduce the misconfiguration with a clean request and capture the full response.
- For subdomain takeover, prove control is possible without actually claiming the resource unless authorized.

## 12. False Positives

- A missing header on a redirect or static asset may not be exploitable.
- Scanner 'weak TLS' output can flag protocols that are not actually enabled — confirm with a handshake.

## 13. Common Mistakes

- Enabling or changing server configuration (e.g. methods) during a test.
- Reporting a missing header without an exploit path or context.

## 14. Remediation

- Set the permissions of files and directories properly so that unauthorized users cannot access critical resources, applying least privilege on the host, in container images, and at the orchestration layer.
- In containers, avoid running as root and avoid `chmod -R 777`/similar broad-permission workarounds; fix the underlying ownership/UID mismatch instead.
- In Kubernetes, set `securityContext` (`runAsNonRoot`, `readOnlyRootFilesystem`, `fsGroup`) and a restrictive `defaultMode` on `Secret`/`ConfigMap` volumes.
- In cloud storage, enable public-access blocking by default and grant access via scoped IAM roles/policies rather than broad ACLs or long-lived, wide-scope SAS tokens.

## 15. Reporting

- **Suggested title:** File Permissions in `<endpoint / parameter>`
- **Severity:** Varies: missing headers often Low; exposed admin/backup or subdomain takeover can be High.
- **Evidence:** the request/response or tool output that proves the issue, exact steps to reproduce, affected URLs/parameters, and demonstrated impact.
- **Mappings:** WSTG-CONF-07 / WSTG 4.2 WSTG-CONF-09; add CWE and OWASP Top 10 where applicable.
- Use the [vulnerability finding template](../../../templates/finding.md).

## 16. Further Reading

- WSTG page: https://wstg.owasp.org/latest/06-Configuration_and_Deployment_Management/07-File_Permissions/
- [CWE-732: Incorrect Permission Assignment for Critical Resource](https://cwe.mitre.org/data/definitions/732.html)
- [Kubernetes: Configure a Security Context for a Pod or Container](https://kubernetes.io/docs/tasks/configure-pod-container/security-context/)
- [Kubernetes: Secrets - defaultMode](https://kubernetes.io/docs/tasks/inject-data-application/distribute-credentials-secure/#set-posix-permissions-for-secret-keys)
- [AWS: Blocking public access to your S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
- [CIS Docker Benchmark](https://www.cisecurity.org/benchmark/docker)

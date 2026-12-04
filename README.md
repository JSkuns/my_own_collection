# my_own_namespace.yandex_cloud_elk

Custom Ansible collection containing a module and role for creating text files on target hosts.

## Contents

### Modules
- `my_own_module` — creates a text file at the specified path with the given content.

### Roles
- `my_own_role` — a wrapper role that uses `my_own_module` with configurable defaults.

## Installation

```bash
ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz

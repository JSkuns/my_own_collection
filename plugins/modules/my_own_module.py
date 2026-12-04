#!/usr/bin/python

# Copyright: (c) 2018, Terry Jones <terry.jones@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Creates a text file on the remote host

version_added: "1.0.0"

description:
    - This module creates a text file at the given path
    - with the given content.

options:
    path:
        description: Path to the file to create.
        required: true
        type: str
    content:
        description: Content to write into the file.
        required: true
        type: str

author:
    - Terekhin V.V.
'''

EXAMPLES = r'''
- name: Create a file with content
  my_own_module:
    path: /tmp/test.txt
    content: "Hello from my module!"
'''

RETURN = r'''
message:
    description: The output message that the test module generates.
    type: str
    returned: always
    sample: 'The file has been successfully created.'
'''

from ansible.module_utils.basic import AnsibleModule
import os

def run_module():
    # Define module params
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )
    
    # Create object AnsibleModule
    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    # We Get the parameter values
    path = module.params['path']
    content = module.params['content']
    
    result = dict(changed=False, message='')
    
    if os.path.exists(path):
        with open(path, 'r') as f:
            if f.read() == content:
                result['message'] = 'The file already exists with the required content.'
                module.exit_json(**result)
    
    # We are Completing the main task
    try:
        with open(path, 'w') as f:
            f.write(content)
        result['changed'] = True
        result['message'] = 'The file has been successfully created.'
        module.exit_json(**result)
    except Exception as e:
        module.fail_json(msg=f"Error: {str(e)}")


def main():
    run_module()


if __name__ == '__main__':
    main()

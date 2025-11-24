# taskservice

[![PyPI - Version](https://img.shields.io/pypi/v/taskservice.svg)](https://pypi.org/project/taskservice)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/taskservice.svg)](https://pypi.org/project/taskservice)

-----

## Table of Contents

- [Installation](#installation)
- [License](#license)

## Installation

```console
pip install taskservice
```

## License

`taskservice` is distributed under the terms of the [MIT](https://spdx.org/licenses/MIT.html) license.

## Design 

Requirement: 

User should be able to 
1. Create a task with title, description and status
2. Update the task with status
3. Delete task
4. Get the task

API:

GET /task/{id}
GET /tasks
POST /task
{
title
desc
status
}
DELETE /task/{id}
PUT /task
{
title
desc
status
}
DB:

task:
id: pk
title
desc
status# taskservice

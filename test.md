
# Python Execution Flow

```mermaid
flowchart TD
    subgraph boot["Boot: Before opening the editor"]
        power["Power on"]
        firmware["CPU executes firmware stored in flash"]
        os["Bootloader loads OS kernel into RAM"]
        power --> firmware --> os
    end

    subgraph save["Stage 1: Write and save"]
        editor["Type in editor: unsaved text in RAM"]
        savefile["Press Ctrl+S: editor requests OS to save"]
        disk["test.py stored as text bytes on SSD or HDD"]
        editor --> savefile --> disk
    end

    subgraph run["Stage 2: Execute and exit"]
        terminal["Enter: python test.py"]
        interpreter["OS starts CPython process"]
        source["CPython reads test.py into memory"]
        bytecode["CPython compiles source into bytecode"]
        cpu["CPU executes native instructions of CPython"]
        output["Terminal displays Hello"]
        exitproc["Process exits: OS reclaims its memory"]

        terminal --> interpreter --> source
        source --> bytecode --> cpu --> output --> exitproc
    end

    os -->|"OS is ready"| editor
    disk -->|"Saved source is read"| source
    disk -->|"User chooses to run"| terminal
```

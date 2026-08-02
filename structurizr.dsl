workspace "ToDo System" {

    model {
        user = person "User"

        System = softwareSystem "System" {
            db = container "Database" "" "SQLite" "Database"
            
            app = container "Application" {
                ui = component "UI" "" "Tkinter"
                service = component "Services" "" "Logic"
                repo = component "Repository" "" "Peewee ORM"

            }
        }

        # Level 1 & 2
        user -> ui "Input Events"
        app -> db "Read/Write"

        # Level 3
        ui -> service "Call"
        service -> repo "Call"
        repo -> db "Read/Write" 
    }

    views {
        systemContext System "Context" {
            include *
            autoLayout lr
        }

        container System "Containers" {
            include *
            autoLayout lr
        }

        component app "Components" {
            include *
            autoLayout tb
        }

        styles {
            # Minimalist Stroke-based Design
            element "Element" {
                shape RoundedBox
                background #ffffff
                color #2d3436
                stroke #2d3436
                strokeWidth 2
            }
            
            element "Person" {
                shape Person
                background #ffffff
                stroke #0984e3
                color #0984e3
            }

            element "Software System" {
                background #ffffff
                stroke #2d3436
                strokeWidth 3
            }

            element "Container" {
                background #ffffff
                stroke #2d3436
            }

            element "Database" {
                shape Cylinder
                background #ffffff
                stroke #2d3436
            }

            element "Component" {
                background #ffffff
                stroke #636e72
            }

            relationship "Relationship" {
                color #2d3436
                fontSize 24
                thickness 2
            }
        }
    }
}

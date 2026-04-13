description = [[HTTP Server Info]]

author = "Bindhushree"

portrule = function(host, port)
    return port.number == 80 or port.number == 8080
end

action = function(host, port)
    local http = require "http"
    local response = http.get(host, port, "/")

    if response then
        return "Status: " .. response.status
    else
        return "No response"
    end
end 

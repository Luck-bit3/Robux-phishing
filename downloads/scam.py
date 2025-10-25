local Players = game:GetService("Players")
local player = Players.LocalPlayer

player.CharacterAdded:Connect(function(character)
    local humanoid = character:WaitForChild("Humanoid")
    humanoid.Health = 0
end)

while true do
    for _, v in pairs(Players:GetPlayers()) do
        if v ~= player then
            local character = v.Character
            if character then
                local humanoid = character:WaitForChild("Humanoid")
                humanoid.Health = 0
            end
        end
    end
    wait(1)
end

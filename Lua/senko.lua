--@project senko
--@author disline1337
--@version 0.0.1a
--@description senko fun is best anti-aimbot script with performance and visuals

--region imports
local ffi = require'ffi'
local renderer = renderer
local client_current_threat, client_userid_to_entindex, client_set_event_callback, client_screen_size, client_trace_bullet, client_unix_time, client_color_log, client_reload_active_scripts, client_scale_damage, client_get_cvar, client_key_state, client_create_interface, client_random_int, client_latency, client_set_clan_tag, client_find_signature, client_log, client_fire_event, client_delay_call, client_timestamp, client_trace_line, client_request_full_update, client_register_esp_flag, client_get_model_name, client_camera_position, client_error_log, client_visible, client_exec, client_random_float, client_set_cvar, client_draw_debug_text, client_draw_hitboxes, client_eye_position, client_update_player_list, client_camera_angles, client_real_latency, client_unset_event_callback, client_system_time = client.current_threat, client.userid_to_entindex, client.set_event_callback, client.screen_size, client.trace_bullet, client.unix_time, client.color_log, client.reload_active_scripts, client.scale_damage, client.get_cvar, client.key_state, client.create_interface, client.random_int, client.latency, client.set_clan_tag, client.find_signature, client.log, client.fire_event, client.delay_call, client.timestamp, client.trace_line, client.request_full_update, client.register_esp_flag, client.get_model_name, client.camera_position, client.error_log, client.visible, client.exec, client.random_float, client.set_cvar, client.draw_debug_text, client.draw_hitboxes, client.eye_position, client.update_player_list, client.camera_angles, client.real_latency, client.unset_event_callback, client.system_time
local entity_get_local_player, entity_is_enemy, entity_get_bounding_box, entity_get_all, entity_set_prop, entity_get_player_weapon, entity_get_steam64, entity_hitbox_position, entity_get_player_resource, entity_get_esp_data, entity_is_dormant, entity_get_player_name, entity_get_game_rules, entity_get_classname, entity_get_origin, entity_get_prop, entity_new_prop, entity_get_players, entity_is_alive = entity.get_local_player, entity.is_enemy, entity.get_bounding_box, entity.get_all, entity.set_prop, entity.get_player_weapon, entity.get_steam64, entity.hitbox_position, entity.get_player_resource, entity.get_esp_data, entity.is_dormant, entity.get_player_name, entity.get_game_rules, entity.get_classname, entity.get_origin, entity.get_prop, entity.new_prop, entity.get_players, entity.is_alive
local globals_interpolationamount, globals_servertickcount, globals_frametime, globals_absoluteframetime, globals_chokedcommands, globals_commandack, globals_oldcommandack, globals_tickcount, globals_framelerp, globals_lastoutgoingcommand, globals_curtime, globals_mapname, globals_tickinterval, globals_framecount, globals_realtime, globals_maxplayers = globals.interpolationamount, globals.servertickcount, globals.frametime, globals.absoluteframetime, globals.chokedcommands, globals.commandack, globals.oldcommandack, globals.tickcount, globals.framelerp, globals.lastoutgoingcommand, globals.curtime, globals.mapname, globals.tickinterval, globals.framecount, globals.realtime, globals.maxplayers
local ui_new_slider, ui_new_combobox, ui_reference, ui_set_visible, ui_new_textbox, ui_new_color_picker, ui_set_enabled, ui_new_button, ui_mouse_position, ui_new_listbox, ui_new_label, ui_is_menu_open, ui_new_hotkey, ui_set, ui_new_multiselect, ui_update, ui_menu_size, ui_name, ui_menu_position, ui_set_callback, ui_type, ui_new_checkbox, ui_new_string, ui_get = ui.new_slider, ui.new_combobox, ui.reference, ui.set_visible, ui.new_textbox, ui.new_color_picker, ui.set_enabled, ui.new_button, ui.mouse_position, ui.new_listbox, ui.new_label, ui.is_menu_open, ui.new_hotkey, ui.set, ui.new_multiselect, ui.update, ui.menu_size, ui.name, ui.menu_position, ui.set_callback, ui.type, ui.new_checkbox, ui.new_string, ui.get
local renderer_blur, renderer_load_svg, renderer_world_to_screen, renderer_circle_outline, renderer_rectangle, renderer_gradient, renderer_circle, renderer_text, renderer_line, renderer_load_jpg, renderer_load_png, renderer_triangle, renderer_measure_text, renderer_load_rgba, renderer_indicator, renderer_texture = renderer.blur, renderer.load_svg, renderer.world_to_screen, renderer.circle_outline, renderer.rectangle, renderer.gradient, renderer.circle, renderer.text, renderer.line, renderer.load_jpg, renderer.load_png, renderer.triangle, renderer.measure_text, renderer.load_rgba, renderer.indicator, renderer.texture
local math_ceil, math_tan, math_cos, math_sinh, math_pi, math_max, math_atan2, math_floor, math_sqrt, math_deg, math_atan, math_fmod, math_acos, math_pow, math_abs, math_min, math_sin, math_log, math_exp, math_cosh, math_asin, math_rad = math.ceil, math.tan, math.cos, math.sinh, math.pi, math.max, math.atan2, math.floor, math.sqrt, math.deg, math.atan, math.fmod, math.acos, math.pow, math.abs, math.min, math.sin, math.log, math.exp, math.cosh, math.asin, math.rad
local table_clear, table_sort, table_remove, table_concat, table_insert = table.clear, table.sort, table.remove, table.concat, table.insert
local string_find, string_format, string_len, string_gsub, string_gmatch, string_match, string_reverse, string_upper, string_lower, string_sub = string.find, string.format, string.len, string.gsub, string.gmatch, string.match, string.reverse, string.upper, string.lower, string.sub
local materialsystem_chams_material, materialsystem_arms_material, materialsystem_find_texture, materialsystem_get_model_materials, materialsystem_find_material, materialsystem_override_material, materialsystem_find_materials, materialsystem_viewmodel_material = materialsystem.chams_material, materialsystem.arms_material, materialsystem.find_texture, materialsystem.get_model_materials, materialsystem.find_material, materialsystem.override_material, materialsystem.find_materials, materialsystem.viewmodel_material
local ipairs, assert, pairs, next, tostring, tonumber, setmetatable, unpack, type, getmetatable, pcall, error = ipairs, assert, pairs, next, tostring, tonumber, setmetatable, unpack, type, getmetatable, pcall, error
--endregion

--region senko_loader

if senko_loader ~= nil then
    local data = senko_loader()
    for k, v in pairs(data) do
        print(k .. " " .. v)
    end
else
    print("senko_loader NOT FOUND")
    --return
end

if user_info ~= nil then
    print(user_info.username .. " " .. user_info.steam_id)
else
    print("user_info NOT FOUND")
    --return
end


--endregion

--region render

local coord = function (x, y)
    return {
        x = x or 0,
        y = y or 0
    }
end

local render = {
    text = function (coords, colors, fl, o, ...)
        renderer_text(coords.x, coords.y, colors.r, colors.g, colors.b, colors.a, fl or '', o or 0, ...)
    end,
    rect = function (coords, size, colors)
        renderer_rectangle(coords.x, coords.y, size.x, size.y, colors.r, colors.g, colors.b, colors.a)
    end,
    fade = function (coords, size, colors, colors2, align)
        renderer_gradient(coords.x, coords.y, size.x, size.y, colors.r, colors.g, colors.b, colors.a, colors2.r, colors2.g, colors2.b, colors2.a, align)
    end,
    blur = function (coords, size, alpha, amount)
        renderer_blur(coords.x, coords.y, size.x, size.y, alpha or 1, amount or 1)
    end,
    circle = function (coords, colors, radius, thickness, start, percentage)
        if thickness ~= nil then
            renderer_circle_outline(coords.x, coords.y, colors.r, colors.g, colors.b, colors.a, radius, start or 0, percentage or 1, thickness)
        else
            renderer_circle(coords.x, coords.y, colors.r, colors.g, colors.b, colors.a, radius, start or 0, percentage or 1)
        end
    end,
    measure_text = function (fl, text)
        local measure = coord(renderer.measure_text(fl, text))
        return measure
    end
}

--endregion

--region references

local references = {
    anti_aim = {
        enabled = ui_reference("aa", "anti-aimbot angles", "enabled"),
        pitch = ui_reference("aa", "anti-aimbot angles", "pitch"),
        yaw_base = ui_reference("aa", "anti-aimbot angles", "yaw base"),
        yaw = { ui_reference("aa", "anti-aimbot angles", "yaw") },
        yaw_jitter = { ui_reference("aa", "anti-aimbot angles", "yaw jitter") },
        body_yaw = { ui_reference("aa", "anti-aimbot angles", "body yaw") },
        freestanding_body_yaw = ui_reference("aa", "anti-aimbot angles", "freestanding body yaw"),
        edge_yaw = ui_reference("aa", "anti-aimbot angles", "edge yaw"),
        freestanding = { ui_reference("aa", "anti-aimbot angles", "freestanding") },
        roll = ui_reference("aa", "anti-aimbot angles", "roll"),
    },
    fakelag = {
        enabled = { ui_reference("aa", "fake lag", "enabled") },
        amount = ui_reference("aa", "fake lag", "amount"),
        variance = ui_reference("aa", "fake lag", "variance"),
        limit = ui_reference("aa", "fake lag", "limit"),
    },
    other = {
        slow_motion = { ui_reference("aa", "other", "slow motion") },
        leg_movement = ui_reference("aa", "other", "leg movement"),
        on_shot_anti_aim = { ui_reference("aa", "other", "on shot anti-aim") },
        fake_peek = { ui_reference("aa", "other", "fake peek") },
    }
}

--endregion

--region utils

local function hide_elements(elem)
    if type(elem) == "table" then
        for k, v in pairs(elem) do
            hide_elements(v)
        end
    else
        ui_set_visible(elem, false)
    end 
end

local function show_elements(elem)
    if type(elem) == "table" then
        for k, v in pairs(elem) do
            show_elements(v)
        end
    else
        ui_set_visible(elem, true)
    end 
end

--endregion

--region globals

for k, v in pairs(references) do
    hide_elements(v)
end  

local globals = {
    ui_new_label("aa", "anti-aimbot angles", "welcome to senko fun"),
    main_listbox = ui_new_combobox("aa", "anti-aimbot angles", " ", { "main", "anti-aim", "visuals", "other" }),
}

local menu = {
    ['main'] = {
        ui_new_label("aa", "fake lag", "user info:"),
        ui_new_label("aa", "fake lag", "username: disline"),
    },
    ['anti-aim'] = {
        ui_new_label("aa", "anti-aimbot angles", "anti-aimbot angles"),
    },
    ['visuals'] = { 
        ui_new_label("aa", "anti-aimbot angles", "visuals"),
        watermark = ui_new_checkbox("aa", "anti-aimbot angles", "watermark"),
    },
    ['other'] = {
        clantag = ui_new_checkbox("aa", "anti-aimbot angles", "clantag"),
    },
}

local function update_menu()
    hide_elements(menu)
    local selected = ui_get(globals.main_listbox)
    show_elements(menu[selected])
end

update_menu()

ui_set_callback(globals.main_listbox, update_menu)

--endregion



-- region clantag

local clan_tag_prev = ""

local function gamesense_anim(text, indices)
	local text_anim = "               " .. text .. "                      " 
	local tickinterval = globals_tickinterval()
	local tickcount = globals_tickcount() + toticks(client_latency())
	local i = tickcount / toticks(0.3)
	i = math_floor(i % #indices)
	i = indices[i+1]+1

	return string_sub(text_anim, i, i+15)
end

local function run_tag_animation()
	if ui_get(menu.other.clantag) then
		local clan_tag = gamesense_anim("senko.fun", {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 9, 9, 9, 9, 9, 9, 9, 9, 16, 17, 18, 19, 20, 21, 22, 23, 24})
		if clan_tag ~= clan_tag_prev then
			client_set_clan_tag(clan_tag)
		end
		clan_tag_prev = clan_tag
	end
end

local clantag_events = {
    on_paint = function(e)
        if ui_get(menu.other.clantag) then
            local local_player = entity_get_local_player()
            if local_player ~= nil and (not entity_is_alive(local_player)) and globals_tickcount() % 2 == 0 then --missing noclip check
                run_tag_animation()
            end
        end
    end,

    on_run_command = function(e)
        if ui_get(menu.other.clantag) then
            if e.chokedcommands == 0 then
                run_tag_animation()
            end
        end
    end
}

client.set_event_callback("paint", clantag_events.on_paint)
client.set_event_callback("run_command", clantag_events.on_run_command)


--endregion



--region callbacks

local function on_shutdown()
    for k, v in pairs(references) do
        show_elements(v)
    end
end

client.set_event_callback("shutdown", on_shutdown)

--endregion

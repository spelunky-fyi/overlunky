## Deprecated functions

> [!CAUTION]
> These functions still exist but their usage is discouraged due to side effects, undefined behavior and confusing naming
> 
> They all have alternatives mentioned here so please use those!



### on_frame

Use `set_callback(function, ON.FRAME)` instead

### on_camp

Use `set_callback(function, ON.CAMP)` instead

### on_level

Use `set_callback(function, ON.LEVEL)` instead

### on_start

Use `set_callback(function, ON.START)` instead

### on_transition

Use `set_callback(function, ON.TRANSITION)` instead

### on_death

Use `set_callback(function, ON.DEATH)` instead

### on_win

Use `set_callback(function, ON.WIN)` instead

### on_screen

Use `set_callback(function, ON.SCREEN)` instead

### on_guiframe

Use `set_callback(function, ON.GUIFRAME)` instead

### load_script

`nil load_script()`<br/>
Same as import().

### generate_particles


> Search script examples for [generate_particles](https://github.com/spelunky-fyi/overlunky/search?l=Lua&q=generate_particles)

`[ParticleEmitterInfo](#ParticleEmitterInfo) generate_particles([PARTICLEEMITTER](#PARTICLEEMITTER) particle_emitter_id, int uid)`<br/>
Use `generate_world_particles`

### draw_line

`nil draw_line(float x1, float y1, float x2, float y2, float thickness, uColor color)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.draw_line` instead

### draw_rect

`nil draw_rect(float x1, float y1, float x2, float y2, float thickness, float rounding, uColor color)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.draw_rect` instead

### draw_rect_filled

`nil draw_rect_filled(float x1, float y1, float x2, float y2, float rounding, uColor color)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.draw_rect_filled` instead

### draw_circle

`nil draw_circle(float x, float y, float radius, float thickness, uColor color)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.draw_circle` instead

### draw_circle_filled

`nil draw_circle_filled(float x, float y, float radius, uColor color)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.draw_circle_filled` instead

### draw_text

`nil draw_text(float x, float y, float size, string text, uColor color)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.draw_text` instead

### draw_image

`nil draw_image(IMAGE image, float x1, float y1, float x2, float y2, float uvx1, float uvy1, float uvx2, float uvy2, uColor color)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.draw_image` instead

### draw_image_rotated

`nil draw_image_rotated(IMAGE image, float x1, float y1, float x2, float y2, float uvx1, float uvy1, float uvx2, float uvy2, uColor color, float angle, float px, float py)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.draw_image_rotated` instead

### window

`nil window(string title, float x, float y, float w, float h, bool movable, function callback)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.window` instead

### win_text

`nil win_text(string text)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_text` instead

### win_separator

`nil win_separator()`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_separator` instead

### win_inline

`nil win_inline()`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_inline` instead

### win_sameline

`nil win_sameline(float offset, float spacing)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_sameline` instead

### win_button

`bool win_button(string text)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_button` instead

### win_input_text

`string win_input_text(string label, string value)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_input_text` instead

### win_input_int

`int win_input_int(string label, int value)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_input_int` instead

### win_input_float

`float win_input_float(string label, float value)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_input_float` instead

### win_slider_int

`int win_slider_int(string label, int value, int min, int max)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_slider_int` instead

### win_drag_int

`int win_drag_int(string label, int value, int min, int max)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_drag_int` instead

### win_slider_float

`float win_slider_float(string label, float value, float min, float max)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_slider_float` instead

### win_drag_float

`float win_drag_float(string label, float value, float min, float max)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_drag_float` instead

### win_check

`bool win_check(string label, bool value)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_check` instead

### win_combo

`int win_combo(string label, int selected, string opts)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_combo` instead

### win_pushid

`nil win_pushid(int id)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_pushid` instead

### win_popid

`nil win_popid()`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_popid` instead

### win_image

`nil win_image(IMAGE image, float width, float height)`<br/>
Use [GuiDrawContext](#GuiDrawContext)`.win_image` instead

### udp_listen

`any udp_listen(string host, int port, function cb)`<br/>
Use the `new` operator on [UdpServer](#UdpServer) instead
The server will be closed lazily by garbage collection once the handle is released. Requires unsafe mode.
<br/>The callback signature is optional<string> on_message(string msg, string src)

### read_prng

`vector<int> read_prng()`<br/>
Read the game prng state. Use [prng](#PRNG):get_pair() instead.

### force_dark_level

`nil force_dark_level(bool g)`<br/>
Set level flag 18 on post room generation instead, to properly force every level to dark

### get_entities


> Search script examples for [get_entities](https://github.com/spelunky-fyi/overlunky/search?l=Lua&q=get_entities)

`vector&lt;int&gt; get_entities()`<br/>
Use `get_entities_by(0, MASK.ANY, LAYER.BOTH)` instead

### get_entities_by_mask


> Search script examples for [get_entities_by_mask](https://github.com/spelunky-fyi/overlunky/search?l=Lua&q=get_entities_by_mask)

`vector&lt;int&gt; get_entities_by_mask([MASK](#MASK) mask)`<br/>
Use `get_entities_by(0, mask, LAYER.BOTH)` instead

### get_entities_by_layer


> Search script examples for [get_entities_by_layer](https://github.com/spelunky-fyi/overlunky/search?l=Lua&q=get_entities_by_layer)

`vector&lt;int&gt; get_entities_by_layer([LAYER](#LAYER) layer)`<br/>
Use `get_entities_by(0, MASK.ANY, layer)` instead

### get_entities_overlapping


> Search script examples for [get_entities_overlapping](https://github.com/spelunky-fyi/overlunky/search?l=Lua&q=get_entities_overlapping)

`vector&lt;int&gt; get_entities_overlapping(array<[ENT_TYPE](#ENT_TYPE)> entity_types, [MASK](#MASK) mask, float sx, float sy, float sx2, float sy2, [LAYER](#LAYER) layer)`<br/>
`vector&lt;int&gt; get_entities_overlapping([ENT_TYPE](#ENT_TYPE) entity_type, [MASK](#MASK) mask, float sx, float sy, float sx2, float sy2, [LAYER](#LAYER) layer)`<br/>
Use `get_entities_overlapping_hitbox` instead

### get_entity_ai_state

`int get_entity_ai_state(int uid)`<br/>
As the name is misleading. use [Movable](#Movable).`move_state` field instead

### set_arrowtrap_projectile

`nil set_arrowtrap_projectile(ENT_TYPE regular_entity_type, ENT_TYPE poison_entity_type)`<br/>
Use [replace_drop](#replace_drop)([DROP](#DROP).ARROWTRAP_WOODENARROW, new_arrow_type) and [replace_drop](#replace_drop)([DROP](#DROP).POISONEDARROWTRAP_WOODENARROW, new_arrow_type) instead

### set_blood_multiplication

`nil set_blood_multiplication(int /default_multiplier/, int vladscape_multiplier)`<br/>
This function never worked properly as too many places in the game individually check for vlads cape and calculate the blood multiplication
`default_multiplier` doesn't do anything due to some changes in last game updates, `vladscape_multiplier` only changes the multiplier to some entities death's blood spit

### steal_input

`nil steal_input(int uid)`<br/>
Deprecated because it's a weird old hack that crashes the game. You can modify inputs in many other ways, like editing `state.player_inputs.player_slot_1.buttons_gameplay` in PRE_UPDATE or a `set_pre_process_input` hook. Steal input from a Player, HiredHand or PlayerGhost.

### return_input

`nil return_input(int uid)`<br/>
Return input previously stolen with [steal_input](#steal_input)

### send_input

`nil send_input(int uid, INPUTS buttons)`<br/>
Send input to entity, has to be previously stolen with [steal_input](#steal_input)

### read_input

`INPUTS read_input(int uid)`<br/>
Use `players[1].input.buttons_gameplay` for only the inputs during the game, or `.buttons` for all the inputs, even during the pause menu
Of course, you can get the [Player](#Player) by other mean, it doesn't need to be the `players` table
You can only read inputs from actual players, HH don't have any inputs

### read_stolen_input

`INPUTS read_stolen_input(int uid)`<br/>
Read input that has been previously stolen with [steal_input](#steal_input)
Use `state.player_inputs.player_slots[player_slot].buttons_gameplay` for only the inputs during the game, or `.buttons` for all the inputs, even during the pause menu

### clear_entity_callback

`nil clear_entity_callback(int uid, CallbackId cb_id)`<br/>
Use `entity.clear_virtual` instead.
Clears a callback that is specific to an entity.

### set_pre_statemachine

`optional<CallbackId> set_pre_statemachine(int uid, function fun)`<br/>
Use `entity:set_pre_update_state_machine` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
`uid` has to be the uid of a `Movable` or else stuff will break.
Sets a callback that is called right before the statemachine, return `true` to skip the statemachine update.
Use this only when no other approach works, this call can be expensive if overused.
Check [here](https://github.com/spelunky-fyi/overlunky/blob/main/docs/extra/virtual-availability.md) to see whether you can use this callback on the entity type you intend to.
<br/>The callback signature is bool statemachine([Entity](#Entity) self)

### set_post_statemachine

`optional<CallbackId> set_post_statemachine(int uid, function fun)`<br/>
Use `entity:set_post_update_state_machine` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
`uid` has to be the uid of a `Movable` or else stuff will break.
Sets a callback that is called right after the statemachine, so you can override any values the satemachine might have set (e.g. `animation_frame`).
Use this only when no other approach works, this call can be expensive if overused.
Check [here](https://github.com/spelunky-fyi/overlunky/blob/main/docs/extra/virtual-availability.md) to see whether you can use this callback on the entity type you intend to.
<br/>The callback signature is nil statemachine([Entity](#Entity) self)

### set_on_destroy

`optional<CallbackId> set_on_destroy(int uid, function fun)`<br/>
Use `entity:set_pre_destroy` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right when an entity is destroyed, e.g. as if by `Entity.destroy()` before the game applies any side effects.
Use this only when no other approach works, this call can be expensive if overused.
<br/>The callback signature is nil on_destroy([Entity](#Entity) self)

### set_on_kill

`optional<CallbackId> set_on_kill(int uid, function fun)`<br/>
Use `entity:set_pre_kill` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right when an entity is eradicated, before the game applies any side effects.
Use this only when no other approach works, this call can be expensive if overused.
<br/>The callback signature is nil on_kill([Entity](#Entity) self, [Entity](#Entity) killer)

### set_on_damage

`optional<CallbackId> set_on_damage(int uid, function fun)`<br/>
Use `entity:set_pre_damage` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right before an entity is damaged, return `true` to skip the game's damage handling.
Note that damage_dealer can be nil ! (long fall, ...)
DO NOT CALL `self:damage()` in the callback !
Use this only when no other approach works, this call can be expensive if overused.
The entity has to be of a [Movable](#Movable) type.
<br/>The callback signature is bool on_damage([Entity](#Entity) self, [Entity](#Entity) damage_dealer, int damage_amount, float vel_x, float vel_y, int stun_amount, int iframes)

### set_pre_floor_update

`optional<CallbackId> set_pre_floor_update(int uid, function fun)`<br/>
Use `entity:set_pre_floor_update` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right before a floor is updated (by killed neighbor), return `true` to skip the game's neighbor update handling.
Use this only when no other approach works, this call can be expensive if overused.
<br/>The callback signature is bool pre_floor_update([Entity](#Entity) self)

### set_post_floor_update

`optional<CallbackId> set_post_floor_update(int uid, function fun)`<br/>
Use `entity:set_post_floor_update` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right after a floor is updated (by killed neighbor).
Use this only when no other approach works, this call can be expensive if overused.
<br/>The callback signature is nil post_floor_update([Entity](#Entity) self)

### set_on_open

`optional<CallbackId> set_on_open(int uid, function fun)`<br/>
Use `entity:set_pre_trigger_action` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right when a container is opened by the player (up+whip)
Use this only when no other approach works, this call can be expensive if overused.
Check [here](https://github.com/spelunky-fyi/overlunky/blob/main/docs/extra/virtual-availability.md) to see whether you can use this callback on the entity type you intend to.
<br/>The callback signature is nil on_open([Entity](#Entity) entity_self, [Entity](#Entity) opener)

### set_pre_collision1

`optional<CallbackId> set_pre_collision1(int uid, function fun)`<br/>
Use `entity:set_pre_collision1` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right before the collision 1 event, return `true` to skip the game's collision handling.
Use this only when no other approach works, this call can be expensive if overused.
Check [here](https://github.com/spelunky-fyi/overlunky/blob/main/docs/extra/virtual-availability.md) to see whether you can use this callback on the entity type you intend to.
<br/>The callback signature is bool pre_collision1([Entity](#Entity) entity_self, [Entity](#Entity) collision_entity)

### set_pre_collision2

`optional<CallbackId> set_pre_collision2(int uid, function fun)`<br/>
Use `entity:set_pre_collision2` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right before the collision 2 event, return `true` to skip the game's collision handling.
Use this only when no other approach works, this call can be expensive if overused.
Check [here](https://github.com/spelunky-fyi/overlunky/blob/main/docs/extra/virtual-availability.md) to see whether you can use this callback on the entity type you intend to.
<br/>The callback signature is bool pre_collision12([Entity](#Entity) self, [Entity](#Entity) collision_entity)

### set_pre_render

`optional<CallbackId> set_pre_render(int uid, function fun)`<br/>
Use `entity.rendering_info:set_pre_render` in combination with `render_info:get_entity` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right after the entity is rendered.
Return `true` to skip the original rendering function and all later pre_render callbacks.
Use this only when no other approach works, this call can be expensive if overused.
<br/>The callback signature is bool render([VanillaRenderContext](#VanillaRenderContext) render_ctx, [Entity](#Entity) self)

### set_post_render

`optional<CallbackId> set_post_render(int uid, function fun)`<br/>
Use `entity.rendering_info:set_post_render` in combination with `render_info:get_entity` instead.
Returns unique id for the callback to be used in [clear_entity_callback](#clear_entity_callback) or `nil` if uid is not valid.
Sets a callback that is called right after the entity is rendered.
Use this only when no other approach works, this call can be expensive if overused.
<br/>The callback signature is nil post_render([VanillaRenderContext](#VanillaRenderContext) render_ctx, [Entity](#Entity) self)

### flip_entity

`nil flip_entity(int uid)`<br/>
Use `Entity:flip` instead

### lock_door_at

`nil lock_door_at(float x, float y)`<br/>
use `Door:unlock` instead

### unlock_door_at

`nil unlock_door_at(float x, float y)`<br/>
use `Door:unlock` instead

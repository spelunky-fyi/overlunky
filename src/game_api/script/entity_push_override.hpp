#include "entity.hpp"  // for Entity
#include <lua.h>       // for lua_State
#include <sol/sol.hpp> // for sol::stack::push, sol::stack_object, ...
#include <type_traits> // for is_same_v

template <typename T>
requires std::is_same_v<T, Entity>
int sol_lua_push(lua_State* L, T* entity)
{
    if (!entity)
        return sol::stack::push(L, sol::lua_nil);

    // need to push raw entity to use for cast_entity without triggering recursion on sol_lua_push
    sol::stack::unqualified_pusher<Entity*>::push(L, entity);
    sol::stack_object entity_obj(L, -1);
    sol::state_view lua(L);
    sol::protected_function cast = lua["cast_entity"];
    sol::protected_function_result res = cast(entity_obj);
    if (!res.valid())
    {
        sol::error err = res;
        throw err;
    }
    if (res.return_count() == 0 || res.get_type() == sol::type::lua_nil)
        // we can just leave the originally pushed entity
        return 1;

    // no idea what's going on, it looks like the top result gets pop from the stack
    // so we rotate the top two so it just pops the raw entity
    lua_insert(L, -2);
    return 1;
}

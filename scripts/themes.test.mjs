import test from 'node:test';
import assert from 'node:assert/strict';
import {themeState} from '../src/lib/themes.mjs';
test('automatic and explicit themes resolve to exactly the same CSS state',()=>{
 assert.equal(themeState('auto',true).theme,themeState('dark',false).theme);
 assert.equal(themeState('auto',false).theme,themeState('light',true).theme);
 assert.deepEqual(themeState('auto',true),{preference:'auto',theme:'dark'});
 assert.deepEqual(themeState('auto',false),{preference:'auto',theme:'light'});
 assert.equal(themeState('dark',false).theme,'dark');
 assert.equal(themeState('light',true).theme,'light');
 assert.equal(themeState('broken',true).preference,'auto');
});

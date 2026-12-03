import test from 'node:test';
import assert from 'node:assert/strict';
import {avatarGradient,avatarInitials} from './media.mjs';
test('initials use names, normalize accents and preserve whole graphemes',()=>{
 assert.equal(avatarInitials('Mark Kim'),'MK');assert.equal(avatarInitials(' GPT '),'GP');assert.equal(avatarInitials('Claude'),'CL');assert.equal(avatarInitials('Ada Lovelace Byron'),'AL');assert.equal(avatarInitials('e\u0301mile'),'ÉM');assert.equal(avatarInitials(undefined,'gpt'),'GP');
});
test('ID gradients are stable, varied and keep white initials readable',()=>{
 assert.deepEqual(avatarGradient('gpt'),avatarGradient('gpt'));assert.notDeepEqual(avatarGradient('gpt'),avatarGradient('claude'));
 const luminance=hex=>{const [r,g,b]=hex.slice(1).match(/../g).map(s=>parseInt(s,16)/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4);return .2126*r+.7152*g+.0722*b;};
 for(let id=0;id<100;id++){
  const [dark,light]=avatarGradient(String(id));assert.ok(luminance(dark)<luminance(light));assert.ok(1.05/(luminance(light)+.05)>=4.5,`White contrast on ${light}`);
 }
});

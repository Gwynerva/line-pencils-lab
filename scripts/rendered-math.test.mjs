import test from 'node:test';
import assert from 'node:assert/strict';
import katex from 'katex';
import {assertRenderedMath,assertMathDelimiters} from './rendered-math.mjs';
test('publication rejects red math errors, missing formulas and raw LaTeX fallbacks',()=>{
 const markdown='A value $x^2$.\n\n```python\nprice = "$ignored$"\n```';
 assert.equal(assertRenderedMath(markdown,katex.renderToString('x^2'),'valid'),1);
 assert.throws(()=>assertRenderedMath(markdown,'<span class="katex-error" style="color:red">ParseError</span>','invalid'),/rendered as an error/);
 assert.throws(()=>assertRenderedMath(markdown,'<p>A value $x^2$.</p>','raw'),/missing or unrendered/);
 assert.throws(()=>assertRenderedMath(markdown,'<p>A value.</p>','missing'),/missing or unrendered/);
});
test('multiline formulas require unambiguous display fences; diagram code is preserved',()=>{
 assert.doesNotThrow(()=>assertMathDelimiters('$$\nx+y\n$$\n\n```mermaid\nA["$$x$$"]\n```','valid'));
 assert.throws(()=>assertMathDelimiters('$$x+y$$','inline-display'),/separate lines/);
 assert.throws(()=>assertMathDelimiters('$$\nx+y','unclosed'),/separate lines/);
 assert.throws(()=>assertMathDelimiters('```mermaid\nA["$$\\notARealCommand$$"]\n```','bad-diagram'),/invalid mathematics inside a Mermaid/);
});

test('unmatched inline math fails while literal escaped dollars and code remain valid',()=>{
 assert.throws(()=>assertMathDelimiters('A formula $x^2 without its closing delimiter.','unclosed-inline'),/unmatched or unrendered/);
 assert.doesNotThrow(()=>assertMathDelimiters("A literal \\$5 and `$code`.", 'literal'));
});

test('publication rejects the red unknown-command fallback inside an otherwise rendered formula',()=>{
 const broken=String.raw`$c_i=b+\tauu_i$`;
 const fallback=katex.renderToString(String.raw`c_i=b+\tauu_i`,{throwOnError:false});
 assert.match(fallback,/cc0000/);
 assert.throws(()=>assertMathDelimiters(broken,'unknown-command'),/invalid mathematical formula/);
 assert.throws(()=>assertRenderedMath(broken,fallback,'red-fallback'),/invalid mathematical formula/);
 assert.doesNotThrow(()=>assertMathDelimiters(String.raw`$c_i=b+\tau u_i$`,'separated-command'));
});

test('rendered math must contain the same formula as Markdown, not stale cached output',()=>{
 assert.throws(()=>assertRenderedMath('$x$',katex.renderToString('y'),'stale'),/differs from Markdown/);
 assert.equal(assertRenderedMath('$x<y$',katex.renderToString('x<y'),'entities'),1);
});

test('Windows line endings match HTML normalization without hiding changed mathematics',()=>{
 const tex='\\begin{aligned}\nx&=1\\\\\ny&=2\n\\end{aligned}';
 const markdown=`$$\r\n${tex.replaceAll('\n','\r\n')}\r\n$$`;
 assert.equal(assertRenderedMath(markdown,katex.renderToString(tex,{displayMode:true}),'crlf'),1);
 assert.throws(()=>assertRenderedMath(markdown,katex.renderToString(tex.replace('y&=2','y&=3'),{displayMode:true}),'crlf-stale'),/differs from Markdown/);
});

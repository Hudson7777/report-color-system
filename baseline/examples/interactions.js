document.addEventListener('click',function(event){
 const source=event.target.closest('button')
 if(!source)return
 const box=source.closest('.cc')
 if(!box)return
 if(source.hasAttribute('data-more')){
  const note=box.querySelector('[data-explain]')
  note.hidden=!note.hidden
  source.textContent=note.hidden?'看计算过程':'收起计算'
  source.setAttribute('aria-expanded',String(!note.hidden))
 }
 const jump=source.dataset.jump
 if(!jump&&!source.dataset.batch)return
 const list=Array.from(box.querySelectorAll('[data-batch]'))
 const item=jump?list.find(b=>b.dataset.batch===jump):source
 if(!item)return
 const selected=jump||item.getAttribute('aria-pressed')!=='true'
 list.forEach(b=>{
  const hit=b===item&&!!selected
  b.closest('tr').classList.toggle('is-selected',hit)
  b.setAttribute('aria-pressed',String(hit))
 })
 if(jump){item.focus({preventScroll:true});item.scrollIntoView({block:'center'})}
})

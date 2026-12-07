"""مولّد تلقائياً — مكتبة pytransitions لـ APL.

مكتبة transitions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية transitions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTRANSITIONS_FUNCS = {
    "ترانسيتيونس_كور_ترانسيتيون": "transitions.core.Transition",
    "ترانسيتيونس_كور_ترانسيتيون_أضف_رد_نداء": "transitions.core.Transition.add_callback",
    "ترانسيتيونس_كور_ترانسيتيون_يكسيكوت": "transitions.core.Transition.execute",
    "ترانسيتيونس_كور_حالة": "transitions.core.State",
    "ترانسيتيونس_كور_حالة_أضف_رد_نداء": "transitions.core.State.add_callback",
    "ترانسيتيونس_كور_حالة_يكسيت": "transitions.core.State.exit",
    "ترانسيتيونس_كور_حالة_ينتير": "transitions.core.State.enter",
    "ترانسيتيونس_كور_شرط": "transitions.core.Condition",
    "ترانسيتيونس_كور_شرط_تشيك": "transitions.core.Condition.check",
    "ترانسيتيونس_كور_ليستيفي": "transitions.core.listify",
    "ترانسيتيونس_كور_ماتشين": "transitions.core.Machine",
    "ترانسيتيونس_كور_ماتشين_أضف_ترانسيتيون": "transitions.core.Machine.add_transition",
    "ترانسيتيونس_كور_ماتشين_أضف_ترانسيتيونس": "transitions.core.Machine.add_transitions",
    "ترانسيتيونس_كور_ماتشين_أضف_حالة": "transitions.core.Machine.add_state",
    "ترانسيتيونس_كور_ماتشين_أضف_ستاتيس": "transitions.core.Machine.add_states",
    "ترانسيتيونس_كور_ماتشين_أضف_موديل": "transitions.core.Machine.add_model",
    "ترانسيتيونس_كور_ماتشين_أضف_ورديريد_ترانسيتيونس": "transitions.core.Machine.add_ordered_transitions",
    "ترانسيتيونس_كور_ماتشين_احذف_ترانسيتيون": "transitions.core.Machine.remove_transition",
    "ترانسيتيونس_كور_ماتشين_احذف_موديل": "transitions.core.Machine.remove_model",
    "ترانسيتيونس_كور_ماتشين_جلب_ترانسيتيونس": "transitions.core.Machine.get_transitions",
    "ترانسيتيونس_كور_ماتشين_جلب_تريجيرس": "transitions.core.Machine.get_triggers",
    "ترانسيتيونس_كور_ماتشين_جلب_حالة": "transitions.core.Machine.get_state",
    "ترانسيتيونس_كور_ماتشين_جلب_موديل_حالة": "transitions.core.Machine.get_model_state",
    "ترانسيتيونس_كور_ماتشين_خطأ": "transitions.core.MachineError",
    "ترانسيتيونس_كور_ماتشين_ديسباتش": "transitions.core.Machine.dispatch",
    "ترانسيتيونس_كور_ماتشين_رد_نداء": "transitions.core.Machine.callback",
    "ترانسيتيونس_كور_ماتشين_ريسولف_كالابل": "transitions.core.Machine.resolve_callable",
    "ترانسيتيونس_كور_ماتشين_ضبط_حالة": "transitions.core.Machine.set_state",
    "ترانسيتيونس_كور_ماتشين_كالباكس": "transitions.core.Machine.callbacks",
    "ترانسيتيونس_كور_ماتشين_هل_حالة": "transitions.core.Machine.is_state",
    "ترانسيتيونس_كور_يفينت": "transitions.core.Event",
    "ترانسيتيونس_كور_يفينت_أضف_ترانسيتيون": "transitions.core.Event.add_transition",
    "ترانسيتيونس_كور_يفينت_أضف_رد_نداء": "transitions.core.Event.add_callback",
    "ترانسيتيونس_كور_يفينت_بيانات": "transitions.core.EventData",
    "ترانسيتيونس_كور_يفينت_بيانات_حدّث": "transitions.core.EventData.update",
    "ترانسيتيونس_كور_يفينت_تريجير": "transitions.core.Event.trigger",
    "ترانسيتيونس_يكسبيريمينتال_وتيلس_أضف_ترانسيتيونس": "transitions.experimental.utils.add_transitions",
    "ترانسيتيونس_يكسبيريمينتال_وتيلس_ترانسيتيون": "transitions.experimental.utils.transition",
    "ترانسيتيونس_يكسبيريمينتال_وتيلس_تريجير_بلاسيهولدير": "transitions.experimental.utils.TriggerPlaceholder",
    "ترانسيتيونس_يكسبيريمينتال_وتيلس_جينيرات_أساس_موديل": "transitions.experimental.utils.generate_base_model",
    "ترانسيتيونس_يكسبيريمينتال_وتيلس_ويث_موديل_ديفينيتيونس": "transitions.experimental.utils.with_model_definitions",
    "ترانسيتيونس_يكسبيريمينتال_وتيلس_يفينت": "transitions.experimental.utils.event",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ترانسيتيون": "transitions.extensions.asyncio.AsyncTransition",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ترانسيتيون_يكسيكوت": "transitions.extensions.asyncio.AsyncTransition.execute",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_حالة": "transitions.extensions.asyncio.AsyncState",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_حالة_يكسيت": "transitions.extensions.asyncio.AsyncState.exit",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_حالة_ينتير": "transitions.extensions.asyncio.AsyncState.enter",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_شرط": "transitions.extensions.asyncio.AsyncCondition",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_شرط_تشيك": "transitions.extensions.asyncio.AsyncCondition.check",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين": "transitions.extensions.asyncio.AsyncMachine",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_أضف_موديل": "transitions.extensions.asyncio.AsyncMachine.add_model",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_احذف_موديل": "transitions.extensions.asyncio.AsyncMachine.remove_model",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_اويت_كل": "transitions.extensions.asyncio.AsyncMachine.await_all",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_بروسيس_كونتيكست": "transitions.extensions.asyncio.AsyncMachine.process_context",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_ديسباتش": "transitions.extensions.asyncio.AsyncMachine.dispatch",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_رد_نداء": "transitions.extensions.asyncio.AsyncMachine.callback",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_سويتش_موديل_كونتيكست": "transitions.extensions.asyncio.AsyncMachine.switch_model_context",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_ماتشين_كالباكس": "transitions.extensions.asyncio.AsyncMachine.callbacks",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_مهلة": "transitions.extensions.asyncio.AsyncTimeout",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_مهلة_إنشاء_تيمير": "transitions.extensions.asyncio.AsyncTimeout.create_timer",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_مهلة_يكسيت": "transitions.extensions.asyncio.AsyncTimeout.exit",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_مهلة_ينتير": "transitions.extensions.asyncio.AsyncTimeout.enter",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_يفينت": "transitions.extensions.asyncio.AsyncEvent",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_يفينت_بيانات": "transitions.extensions.asyncio.AsyncEventData",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_اسينك_يفينت_تريجير": "transitions.extensions.asyncio.AsyncEvent.trigger",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_ترانسيتيون": "transitions.extensions.asyncio.NestedAsyncTransition",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_حالة": "transitions.extensions.asyncio.NestedAsyncState",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_حالة_سكوبيد_يكسيت": "transitions.extensions.asyncio.NestedAsyncState.scoped_exit",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_حالة_سكوبيد_ينتير": "transitions.extensions.asyncio.NestedAsyncState.scoped_enter",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_يفينت": "transitions.extensions.asyncio.NestedAsyncEvent",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_نيستيد_اسينك_يفينت_تريجير_نيستيد": "transitions.extensions.asyncio.NestedAsyncEvent.trigger_nested",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_هيرارتشيكال_اسينك_ماتشين": "transitions.extensions.asyncio.HierarchicalAsyncMachine",
    "ترانسيتيونس_يكستينسيونس_اسينسيو_هيرارتشيكال_اسينك_ماتشين_تريجير_يفينت": "transitions.extensions.asyncio.HierarchicalAsyncMachine.trigger_event",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف": "transitions.extensions.diagrams_base.BaseGraph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_جلب_جراف": "transitions.extensions.diagrams_base.BaseGraph.get_graph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_جينيرات": "transitions.extensions.diagrams_base.BaseGraph.generate",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_ريسيت_ستيلينج": "transitions.extensions.diagrams_base.BaseGraph.reset_styling",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_ضبط_بريفياوس_ترانسيتيون": "transitions.extensions.diagrams_base.BaseGraph.set_previous_transition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_أساس_أساس_جراف_ضبط_نود_ستيل": "transitions.extensions.diagrams_base.BaseGraph.set_node_style",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف": "transitions.extensions.diagrams_pygraphviz.Graph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_جلب_جراف": "transitions.extensions.diagrams_pygraphviz.Graph.get_graph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_جينيرات": "transitions.extensions.diagrams_pygraphviz.Graph.generate",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_ريسيت_ستيلينج": "transitions.extensions.diagrams_pygraphviz.Graph.reset_styling",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_ضبط_بريفياوس_ترانسيتيون": "transitions.extensions.diagrams_pygraphviz.Graph.set_previous_transition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_جراف_ضبط_نود_ستيل": "transitions.extensions.diagrams_pygraphviz.Graph.set_node_style",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_نيستيد_جراف": "transitions.extensions.diagrams_pygraphviz.NestedGraph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_نيستيد_جراف_ضبط_بريفياوس_ترانسيتيون": "transitions.extensions.diagrams_pygraphviz.NestedGraph.set_previous_transition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_بيجرافيز_نيستيد_جراف_ضبط_نود_ستيل": "transitions.extensions.diagrams_pygraphviz.NestedGraph.set_node_style",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ترانسيتيون_جراف_سوبورت": "transitions.extensions.diagrams.TransitionGraphSupport",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين": "transitions.extensions.diagrams.GraphMachine",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_أضف_ترانسيتيون": "transitions.extensions.diagrams.GraphMachine.add_transition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_أضف_ستاتيس": "transitions.extensions.diagrams.GraphMachine.add_states",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_أضف_موديل": "transitions.extensions.diagrams.GraphMachine.add_model",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_احذف_ترانسيتيون": "transitions.extensions.diagrams.GraphMachine.remove_transition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جراف_ماتشين_جلب_كومبينيد_جراف": "transitions.extensions.diagrams.GraphMachine.get_combined_graph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف": "transitions.extensions.diagrams_graphviz.Graph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_جلب_جراف": "transitions.extensions.diagrams_graphviz.Graph.get_graph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_جينيرات": "transitions.extensions.diagrams_graphviz.Graph.generate",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_دراو": "transitions.extensions.diagrams_graphviz.Graph.draw",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_ريسيت_ستيلينج": "transitions.extensions.diagrams_graphviz.Graph.reset_styling",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_ضبط_بريفياوس_ترانسيتيون": "transitions.extensions.diagrams_graphviz.Graph.set_previous_transition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_جراف_ضبط_نود_ستيل": "transitions.extensions.diagrams_graphviz.Graph.set_node_style",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_صفّي_ستاتيس": "transitions.extensions.diagrams_graphviz.filter_states",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_نيستيد_جراف": "transitions.extensions.diagrams_graphviz.NestedGraph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_نيستيد_جراف_ضبط_بريفياوس_ترانسيتيون": "transitions.extensions.diagrams_graphviz.NestedGraph.set_previous_transition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_جرافيز_نيستيد_جراف_ضبط_نود_ستيل": "transitions.extensions.diagrams_graphviz.NestedGraph.set_node_style",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف": "transitions.extensions.diagrams_mermaid.Graph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_جلب_جراف": "transitions.extensions.diagrams_mermaid.Graph.get_graph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_جينيرات": "transitions.extensions.diagrams_mermaid.Graph.generate",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_ريسيت_ستيلينج": "transitions.extensions.diagrams_mermaid.Graph.reset_styling",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_ضبط_بريفياوس_ترانسيتيون": "transitions.extensions.diagrams_mermaid.Graph.set_previous_transition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_جراف_ضبط_نود_ستيل": "transitions.extensions.diagrams_mermaid.Graph.set_node_style",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_ديجراف_موك": "transitions.extensions.diagrams_mermaid.DigraphMock",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_ديجراف_موك_دراو": "transitions.extensions.diagrams_mermaid.DigraphMock.draw",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_نيستيد_جراف": "transitions.extensions.diagrams_mermaid.NestedGraph",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_نيستيد_جراف_ضبط_بريفياوس_ترانسيتيون": "transitions.extensions.diagrams_mermaid.NestedGraph.set_previous_transition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_ميرميد_نيستيد_جراف_ضبط_نود_ستيل": "transitions.extensions.diagrams_mermaid.NestedGraph.set_node_style",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_نيستيد_جراف_ترانسيتيون": "transitions.extensions.diagrams.NestedGraphTransition",
    "ترانسيتيونس_يكستينسيونس_دياجرامس_هيرارتشيكال_جراف_ماتشين": "transitions.extensions.diagrams.HierarchicalGraphMachine",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_أضف_حالة_فيتوريس": "transitions.extensions.states.add_state_features",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_إعادة_محاولة": "transitions.extensions.states.Retry",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_إعادة_محاولة_ينتير": "transitions.extensions.states.Retry.enter",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_تاجس": "transitions.extensions.states.Tags",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_خطأ": "transitions.extensions.states.Error",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_خطأ_ينتير": "transitions.extensions.states.Error.enter",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_فولاتيل": "transitions.extensions.states.Volatile",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_فولاتيل_وبجيكت": "transitions.extensions.states.VolatileObject",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_فولاتيل_يكسيت": "transitions.extensions.states.Volatile.exit",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_فولاتيل_ينتير": "transitions.extensions.states.Volatile.enter",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_مهلة": "transitions.extensions.states.Timeout",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_مهلة_يكسيت": "transitions.extensions.states.Timeout.exit",
    "ترانسيتيونس_يكستينسيونس_ستاتيس_مهلة_ينتير": "transitions.extensions.states.Timeout.enter",
    "ترانسيتيونس_يكستينسيونس_فاكتوري_اسينك_جراف_ماتشين": "transitions.extensions.factory.AsyncGraphMachine",
    "ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_جراف_ماتشين": "transitions.extensions.factory.LockedGraphMachine",
    "ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_جراف_ماتشين_فورمات_ريفيرينسيس": "transitions.extensions.factory.LockedGraphMachine.format_references",
    "ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_هيرارتشيكال_جراف_ماتشين": "transitions.extensions.factory.LockedHierarchicalGraphMachine",
    "ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_هيرارتشيكال_جراف_ماتشين_فورمات_ريفيرينسيس": "transitions.extensions.factory.LockedHierarchicalGraphMachine.format_references",
    "ترانسيتيونس_يكستينسيونس_فاكتوري_لوكيد_هيرارتشيكال_ماتشين": "transitions.extensions.factory.LockedHierarchicalMachine",
    "ترانسيتيونس_يكستينسيونس_فاكتوري_ماتشين_فاكتوري": "transitions.extensions.factory.MachineFactory",
    "ترانسيتيونس_يكستينسيونس_فاكتوري_ماتشين_فاكتوري_جلب_بريديفينيد": "transitions.extensions.factory.MachineFactory.get_predefined",
    "ترانسيتيونس_يكستينسيونس_فاكتوري_هيرارتشيكال_اسينك_جراف_ماتشين": "transitions.extensions.factory.HierarchicalAsyncGraphMachine",
    "ترانسيتيونس_يكستينسيونس_لوكينج_بيكلابل_قفل": "transitions.extensions.locking.PicklableLock",
    "ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_ماتشين": "transitions.extensions.locking.LockedMachine",
    "ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_ماتشين_أضف_موديل": "transitions.extensions.locking.LockedMachine.add_model",
    "ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_ماتشين_احذف_موديل": "transitions.extensions.locking.LockedMachine.remove_model",
    "ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_يفينت": "transitions.extensions.locking.LockedEvent",
    "ترانسيتيونس_يكستينسيونس_لوكينج_لوكيد_يفينت_تريجير": "transitions.extensions.locking.LockedEvent.trigger",
    "ترانسيتيونس_يكستينسيونس_لوكينج_نيستيد": "transitions.extensions.locking.nested",
    "ترانسيتيونس_يكستينسيونس_لوكينج_يدينت_ماناجير": "transitions.extensions.locking.IdentManager",
    "ترانسيتيونس_يكستينسيونس_ماركوب_ريب": "transitions.extensions.markup.rep",
    "ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين": "transitions.extensions.markup.MarkupMachine",
    "ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_أضف_ترانسيتيون": "transitions.extensions.markup.MarkupMachine.add_transition",
    "ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_أضف_ستاتيس": "transitions.extensions.markup.MarkupMachine.add_states",
    "ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_احذف_ترانسيتيون": "transitions.extensions.markup.MarkupMachine.remove_transition",
    "ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_جلب_ماركوب_إعداد": "transitions.extensions.markup.MarkupMachine.get_markup_config",
    "ترانسيتيونس_يكستينسيونس_ماركوب_ماركوب_ماتشين_فورمات_ريفيرينسيس": "transitions.extensions.markup.MarkupMachine.format_references",
    "ترانسيتيونس_يكستينسيونس_ماركوب_هيرارتشيكال_ماركوب_ماتشين": "transitions.extensions.markup.HierarchicalMarkupMachine",
    "ترانسيتيونس_يكستينسيونس_نيستينج_ريسولف_وردير": "transitions.extensions.nesting.resolve_order",
    "ترانسيتيونس_يكستينسيونس_نيستينج_فونكتيون_غلاف": "transitions.extensions.nesting.FunctionWrapper",
    "ترانسيتيونس_يكستينسيونس_نيستينج_فونكتيون_غلاف_أضف": "transitions.extensions.nesting.FunctionWrapper.add",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_ترانسيتيون": "transitions.extensions.nesting.NestedTransition",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة": "transitions.extensions.nesting.NestedState",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة_أضف_سوبستات": "transitions.extensions.nesting.NestedState.add_substate",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة_أضف_سوبستاتيس": "transitions.extensions.nesting.NestedState.add_substates",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة_سكوبيد_يكسيت": "transitions.extensions.nesting.NestedState.scoped_exit",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_حالة_سكوبيد_ينتير": "transitions.extensions.nesting.NestedState.scoped_enter",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_يفينت": "transitions.extensions.nesting.NestedEvent",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_يفينت_بيانات": "transitions.extensions.nesting.NestedEventData",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_يفينت_تريجير": "transitions.extensions.nesting.NestedEvent.trigger",
    "ترانسيتيونس_يكستينسيونس_نيستينج_نيستيد_يفينت_تريجير_نيستيد": "transitions.extensions.nesting.NestedEvent.trigger_nested",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين": "transitions.extensions.nesting.HierarchicalMachine",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_أضف_ترانسيتيون": "transitions.extensions.nesting.HierarchicalMachine.add_transition",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_أضف_ستاتيس": "transitions.extensions.nesting.HierarchicalMachine.add_states",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_أضف_موديل": "transitions.extensions.nesting.HierarchicalMachine.add_model",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_أضف_ورديريد_ترانسيتيونس": "transitions.extensions.nesting.HierarchicalMachine.add_ordered_transitions",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_إلى_حالة": "transitions.extensions.nesting.HierarchicalMachine.to_state",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_احذف_ترانسيتيون": "transitions.extensions.nesting.HierarchicalMachine.remove_transition",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_بويلد_حالة_تري": "transitions.extensions.nesting.HierarchicalMachine.build_state_tree",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_تريجير_يفينت": "transitions.extensions.nesting.HierarchicalMachine.trigger_event",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_ترانسيتيونس": "transitions.extensions.nesting.HierarchicalMachine.get_transitions",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_تريجيرس": "transitions.extensions.nesting.HierarchicalMachine.get_triggers",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_جلوبال_اسم": "transitions.extensions.nesting.HierarchicalMachine.get_global_name",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_حالة": "transitions.extensions.nesting.HierarchicalMachine.get_state",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_ستاتيس": "transitions.extensions.nesting.HierarchicalMachine.get_states",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_نيستيد_ترانسيتيونس": "transitions.extensions.nesting.HierarchicalMachine.get_nested_transitions",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_نيستيد_تريجيرس": "transitions.extensions.nesting.HierarchicalMachine.get_nested_triggers",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_جلب_نيستيد_حالة_ناميس": "transitions.extensions.nesting.HierarchicalMachine.get_nested_state_names",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_ضبط_حالة": "transitions.extensions.nesting.HierarchicalMachine.set_state",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_عند_يكسيت": "transitions.extensions.nesting.HierarchicalMachine.on_exit",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_عند_ينتير": "transitions.extensions.nesting.HierarchicalMachine.on_enter",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_هل_حالة": "transitions.extensions.nesting.HierarchicalMachine.is_state",
    "ترانسيتيونس_يكستينسيونس_نيستينج_هيرارتشيكال_ماتشين_يملك_تريجير": "transitions.extensions.nesting.HierarchicalMachine.has_trigger",
}

PYTRANSITIONS_CONSTS = {
}

IMPORT_MODULES = ['transitions', 'transitions.core', 'transitions.experimental.utils', 'transitions.extensions.asyncio', 'transitions.extensions.diagrams', 'transitions.extensions.diagrams_base', 'transitions.extensions.diagrams_graphviz', 'transitions.extensions.diagrams_mermaid', 'transitions.extensions.diagrams_pygraphviz', 'transitions.extensions.factory', 'transitions.extensions.locking', 'transitions.extensions.markup', 'transitions.extensions.nesting', 'transitions.extensions.states']
IMPORT_CHECK = r"(?<![\w.])(?:transitions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTRANSITIONS_HELP = [
    "# pytransitions - مكتبة transitions للغة APL",
]

_PYTRANSITIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytransitions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTRANSITIONS_CONSTS:
        return PYTRANSITIONS_CONSTS[word]
    if word in PYTRANSITIONS_FUNCS:
        return PYTRANSITIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTRANSITIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTRANSITIONS_TOKEN.sub(_pytransitions_replace, text)

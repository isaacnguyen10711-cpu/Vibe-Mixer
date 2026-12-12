type DifferentMoodsButtonProps = {
    onClick: () => void;
};

function DifferentMoodsButton(props: DifferentMoodsButtonProps) {
    return (
        <button
            type="button"
            className="inline-flex min-h-12 w-32 items-center justify-center rounded-xl border-2 border-violet-500 bg-white px-2 py-2 text-sm font-semibold leading-tight text-violet-700 transition-colors duration-200 hover:cursor-pointer hover:border-violet-600 hover:bg-violet-50 focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-violet-600 active:scale-95 md:w-38 md:text-base lg:py-3 lg:w-48 lg:text-lg"
            onClick={props.onClick}
        >
            Different Moods?
        </button>
    );
}

export default DifferentMoodsButton;
